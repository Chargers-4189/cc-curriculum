#!/usr/bin/env python3
"""Publish courses, lessons, homework, and check-ins from this repo to Charging Courses.

Each page is built with build.py and sent to the site. Pages that already match get skipped, and
anything that isn't on the site yet gets made (its id is saved in tools/lms/ids.yaml).

    ccm publish --dry-run                    # show what would change
    ccm publish                              # update every course on the site
    ccm publish courses/01-fundamentals/05-loops/01-while-loops   # just one lesson
    ccm publish courses/02-object-oriented   # make a new course

A new course only gets made when you name its folder, and it starts unpublished so you can look it
over. New lessons, homework, and check-ins are published right away, unless you add --draft: then
they're made unpublished, and you publish each one on the site when it's ready. Names come from course.yaml,
chapter.yaml, the lesson folder ("02-for-loops" is "For Loops"), and "<title> (Homework)". You can
rename things on the site later and publishing will leave the names alone.

Put your API token in .env as CC_API_TOKEN=lh_... (Dashboard -> Developers -> API Access, with
create, read, and update for courses, chapters, activities, and assignments).

After each publish, tools/lms/published.json remembers what each page looked like. If someone
edits a page on the site after that, publishing skips it and shows you the changes. Use ccm pull
to copy them into the repo, or --force to replace them. For a page with no images, new images in
Markdown become upload notes. Add the images in the editor, remove the notes, and publish again.
Pages with existing images still require matching image counts, since images are reused in order.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import mimetypes
import os
import re
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import build  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ui import Spinner, echo  # noqa: E402

API = build.SITE + "/api/v1"
ROOT = build.ROOT
COURSES = ROOT / "courses"
IDS = build.IDS
NUM = re.compile(r"^\d{2}-")
SMALL_WORDS = {"a", "an", "and", "as", "at", "by", "for", "in", "of", "on", "or", "the", "to", "vs"}


# ------------------------------------------------------------------ colors ---

COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR")


def paint(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if COLOR else text


def status_color(result: str) -> str:
    """Green = changed, yellow = would change, dim = nothing to do, red = needs you."""
    if result.startswith(("SKIPPED", "WARNING")):
        return "1;31"
    if result.startswith(("would", "filled")):
        return "33"
    if result.startswith(("updated", "created", "linked", "put ")):
        return "32"
    return "2"


COUNTS: dict[str, int] = {}


def show(kind: str, name: str, result: str) -> None:
    first, _, rest = result.partition("\n")
    COUNTS[status_color(first)] = COUNTS.get(status_color(first), 0) + 1
    label = f"{name}: " if name else ""
    echo(f"{paint('36', f'{kind:8}')}  {label}{paint(status_color(first), first)}" + ("\n" + rest if rest else ""))


# ------------------------------------------------------------------- state ---
# A fingerprint of what each page looked like right after we last uploaded it.

STATE_FILE = Path(__file__).parent / "published.json"


def load_state() -> dict:
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


STATE = load_state()


def fingerprint(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()[:16]


def remember(act: str, live) -> None:
    STATE[act] = fingerprint(live)
    write_state()


def write_state() -> None:
    STATE_FILE.write_text(
        json.dumps(dict(sorted(STATE.items())), indent=2) + "\n", encoding="utf-8"
    )


CREATED: set[str] = set()  # pages made by this run


WAITING = "waiting-for-images"  # in published.json: filled in with image notes, images not added yet


def edited_on_site(act: str, live) -> bool:
    """True if the page changed on the site since we last uploaded it (or we never uploaded it)."""
    return act not in CREATED and STATE.get(act) not in (fingerprint(live), fingerprint(normalized(live)))


def page_text(doc) -> list[str]:
    """One line of plain text per block, for showing what changed."""
    lines = []
    for block in (doc or {}).get("content") or []:
        parts: list[str] = []
        walk(block, lambda n: parts.append(n.get("text", "") if n.get("type") == "text"
                                           else " " if n.get("type") in ("paragraph", "heading") else ""))
        if block.get("type") == "blockImage":
            parts = ["[image]"]
        elif block.get("type") in ("blockCode", "blockQuiz"):
            parts = [f"[{block['type']}]"]
        line = " ".join("".join(parts).split())
        if line:
            lines.append(line)
    return lines


def changes(old: list[str], new: list[str], limit: int = 8) -> str:
    """The lines that differ, - for the site version and + for the repo version."""
    out = []
    for d in difflib.unified_diff(old, new, lineterm="", n=0):
        if d.startswith(("---", "+++", "@@")):
            continue
        line = d[:160] + ("..." if len(d) > 160 else "")
        out.append("      " + paint("31" if d.startswith("-") else "32", line))
    more = f"\n      ... and {len(out) - limit} more" if len(out) > limit else ""
    return "\n".join(out[:limit]) + more


# --------------------------------------------------------------------- api ---

def token() -> str:
    t = os.environ.get("CC_API_TOKEN", "").strip()
    env = ROOT / ".env"
    if not t and env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition("=")
            if key.strip() == "CC_API_TOKEN":
                t = value.strip().strip("'\"")
    if not t:
        sys.exit("No API token. Add CC_API_TOKEN=lh_... to .env (see --help).")
    return t


class Api:
    def __init__(self, tok: str):
        self.auth = {"Authorization": f"Bearer {tok}", "Accept": "application/json",
                     "User-Agent": "cc-curriculum-publish"}

    def call(self, method: str, path: str, body=None, form: dict | None = None):
        headers = dict(self.auth)
        data = None
        if form is not None:
            data, ctype = multipart(form)
            headers["Content-Type"] = ctype
        elif body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
        for _ in range(5):
            req = urllib.request.Request(API + path, data=data, method=method, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    raw = r.read()
                    return json.loads(raw) if raw else None
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    time.sleep(int(e.headers.get("Retry-After") or 5))
                    continue
                detail = e.read().decode(errors="replace")[:300]
                raise SystemExit(f"{method} {path} -> {e.code}: {detail}") from None
        raise SystemExit(f"{method} {path}: still rate limited after 5 tries")

    def get(self, p):
        return self.call("GET", p)

    def put(self, p, b):
        return self.call("PUT", p, b)

    def post(self, p, b=None, form=None):
        return self.call("POST", p, b, form)


def multipart(fields: dict) -> tuple[bytes, str]:
    """fields: name -> str, or name -> Path (sent as a file)."""
    boundary = "----cc" + uuid.uuid4().hex
    out = bytearray()
    for name, value in fields.items():
        out += f"--{boundary}\r\n".encode()
        if isinstance(value, Path):
            ctype = mimetypes.guess_type(value.name)[0] or "application/octet-stream"
            out += (f'Content-Disposition: form-data; name="{name}"; filename="{value.name}"\r\n'
                    f"Content-Type: {ctype}\r\n\r\n").encode()
            out += value.read_bytes()
        else:
            out += f'Content-Disposition: form-data; name="{name}"\r\n\r\n{value}'.encode()
        out += b"\r\n"
    out += f"--{boundary}--\r\n".encode()
    return bytes(out), f"multipart/form-data; boundary={boundary}"


# ------------------------------------------------------------------- repo ---

def numbered(folder: Path, marker: str) -> list[Path]:
    return sorted(p for p in folder.iterdir() if p.is_dir() and NUM.match(p.name) and (p / marker).exists())


def read_yaml(path: Path) -> dict:
    return (yaml.safe_load(path.read_text(encoding="utf-8")) or {}) if path.exists() else {}


def lesson_title(folder: Path) -> str:
    words = NUM.sub("", folder.name).split("-")
    return " ".join(w if i and w in SMALL_WORDS else w[:1].upper() + w[1:] for i, w in enumerate(words))


def homework_of(lesson: Path) -> list[Path]:
    ex = lesson / "exercises"
    if not ex.is_dir():
        return []
    return [p for p in sorted(ex.iterdir())
            if (p / "prompt.md").exists() and build.front_matter(p / "prompt.md")[0].get("type") == "homework"]


def checkins_after(lesson: Path) -> list[Path]:
    """Check-ins (courses/<course>/check-ins/*.yaml) that go right after this lesson."""
    course = COURSES / key(lesson).split("/")[0]
    folder = course / "check-ins"
    if not folder.is_dir():
        return []
    return [f for f in sorted(folder.glob("*.yaml"))
            if str(build.read_checkin(f).get("after", "")).strip("/") == str(lesson.relative_to(course))]


def section(name: str) -> dict:
    """A section of ids.yaml, created if it's missing or empty."""
    if not isinstance(IDS.get(name), dict):
        IDS[name] = {}
    return IDS[name]


SECTION = {"lesson": "lessons", "homework": "homework", "checkin": "checkins"}


def id_key(kind: str, item: Path) -> str:
    return hw_name(item) if kind == "homework" else key(item)


def page_id(kind: str, item: Path) -> str | None:
    return (IDS.get(SECTION[kind]) or {}).get(id_key(kind, item))


def hw_name(ex: Path) -> str:
    return ex.name.split("-", 1)[1]


def key(path: Path) -> str:
    return str(path.relative_to(COURSES))


def write_ids() -> None:
    def block(name, comment, mapping):
        lines = [f"{name}:  # {comment}"] + [f"  {k}: {v}" for k, v in (mapping or {}).items()]
        return "\n".join(lines) + "\n"
    text = ("# Where each course, lesson and homework lives on Charging Courses (chargingcourses.com).\n"
            "# The ids are the last part of the page's address: /course/<course>/activity/<activity>\n"
            "# tools/lms/publish.py fills these in when it creates something on the site,\n"
            "# and tools/lms/build.py uses them to turn lesson links into Charging Courses links.\n\n"
            f"org: {IDS.get('org', 1)}  # organization id on Charging Courses\n\n"
            + block("courses", "course folder (under courses/) -> course", IDS.get("courses")) + "\n"
            + block("chapters", "chapter folder (under courses/) -> chapter id", dict(sorted((IDS.get("chapters") or {}).items()))) + "\n"
            + block("lessons", "lesson folder (under courses/) -> activity", dict(sorted((IDS.get("lessons") or {}).items()))) + "\n"
            + block("homework", "exercise name -> assignment activity", IDS.get("homework")) + "\n"
            + block("checkins", "check-in file (under courses/) -> assignment activity", IDS.get("checkins")))
    build.IDS_FILE.write_text(text, encoding="utf-8")


# ----------------------------------------------------------------- helpers ---

def walk(node, fn):
    if isinstance(node, dict):
        fn(node)
        for c in node.get("content") or []:
            walk(c, fn)


def node_types(doc) -> set[str]:
    out: set[str] = set()
    walk(doc, lambda n: out.add(n.get("type")))
    return out


def images(doc, *, include_notes: bool = False) -> list[dict]:
    out: list[dict] = []

    def collect(node):
        if node.get("type") == "blockImage" or (include_notes and is_image_note(node)):
            out.append(node)

    walk(doc, collect)
    return out


def fill_images(node, imgs):
    """Swap build.py's __image placeholders for image blocks (in order)."""
    if isinstance(node, dict):
        if node.get("type") == "__image":
            return imgs[node["attrs"]["index"]]
        if "content" in node:
            node["content"] = [fill_images(c, imgs) for c in node["content"]]
    return node


def image_node(block: dict) -> dict:
    return {"type": "blockImage", "attrs": {
        "blockObject": block, "size": None, "alignment": "center", "unsplash_url": None,
        "unsplash_photographer_name": None, "unsplash_photographer_url": None, "unsplash_photo_url": None}}


def simple(name: str) -> str:
    """Names compared loosely: 'Welcome!' matches 'welcome', 'PlugNMeet' matches 'Plugnmeet'."""
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def image_note(src: str) -> dict:
    return {"type": "callout", "attrs": {"type": "warning", "dismissible": False}, "content": [
        {"type": "paragraph", "content": [{"type": "text", "text": f"Add the image {src} from the repo here, "
                                           "then delete this note."}]}]}


def is_image_note(node: dict) -> bool:
    if node.get("type") != "callout":
        return False
    lines = page_text({"content": [node]})
    return (
        len(lines) == 1
        and lines[0].startswith("Add the image ")
        and lines[0].endswith(" from the repo here, then delete this note.")
    )


def waiting_state(doc: dict, sources: list[str]) -> str:
    """Track the page while allowing upload notes to become images in the same places."""

    def with_slots(node):
        if node.get("type") == "blockImage" or is_image_note(node):
            return {"type": "__image"}
        if node.get("content"):
            return {**node, "content": [with_slots(c) for c in node["content"]]}
        return node

    return f"{WAITING}:{fingerprint([sources, normalized(with_slots(trimmed(doc)))])}"


def normalized(node):
    """The editor fills in settings it doesn't use (like "type": null on lists) when a page is
    saved there. Drop those so a page that was only opened and saved still matches."""
    if isinstance(node, dict):
        out = {}
        for k, v in node.items():
            if k == "attrs" and isinstance(v, dict):
                v = {ak: av for ak, av in v.items() if av is not None}
                if not v:
                    continue
            if k == "marks" and isinstance(v, list):   # the editor reorders marks (bold, link...)
                v = sorted(v, key=lambda m: json.dumps(m, sort_keys=True))
            out[k] = normalized(v)
        return out
    if isinstance(node, list):
        return [normalized(n) for n in node]
    return node


def same(a, b) -> bool:
    return json.dumps(normalized(a), sort_keys=True) == json.dumps(normalized(b), sort_keys=True)


def trimmed(doc: dict) -> dict:
    """The editor adds an empty paragraph at the end of a page; ignore it when comparing."""
    blocks = list(doc.get("content") or [])
    while blocks and blocks[-1] == {"type": "paragraph"}:
        blocks.pop()
    return {**doc, "content": blocks}


def covers(live, want) -> bool:
    """True if everything in `want` is already in `live` (extra keys the site adds are ignored)."""
    if isinstance(want, dict):
        return isinstance(live, dict) and all(covers(live.get(k), v) for k, v in want.items())
    return same(live, want)


# ------------------------------------------------------------------ create ---

class Creator:
    """Creates whatever in one course folder isn't on the site yet, then puts it in repo order."""

    def __init__(self, api: Api, course: Path, args):
        self.api, self.course, self.args = api, course, args
        self.log: list[str] = []
        self.made = False

    def say(self, what: str) -> None:
        self.log.append(("would create " if self.args.dry_run else "created ") + what)

    def run(self, lessons: list[Path]) -> list[str]:
        cid = (IDS.get("courses") or {}).get(self.course.name)
        if not cid:
            cid = self.create_course()
            if not cid:
                return self.log
        meta = self.api.get(f"/courses/course_{cid}/meta?with_unpublished_activities=true&slim=true")
        self.course_id, org = meta["id"], meta["org_id"]
        IDS.setdefault("org", org)
        chapters = {c["id"]: c for c in meta["chapters"]}
        act_chapter = {a["activity_uuid"].removeprefix("activity_"): c["id"]
                       for c in meta["chapters"] for a in c["activities"]}
        act_id = {a["activity_uuid"].removeprefix("activity_"): a["id"]
                  for c in meta["chapters"] for a in c["activities"]}
        order = [[c["id"], [a["id"] for a in c["activities"]]] for c in meta["chapters"]]
        before = json.dumps(order)
        repo_acts: dict[int, list[int]] = {}  # site chapter -> its pages from the repo, in repo order

        repo_rank: dict[int, int] = {}  # site chapter -> position in the repo
        for ch_dir in numbered(self.course, "chapter.yaml"):
            ch_lessons = [l for l in numbered(ch_dir, "lecture.md") if l in lessons]
            if not ch_lessons:
                found = self.find_chapter(ch_dir, act_chapter, chapters)
                if found is not None:
                    repo_rank.setdefault(found, len(repo_rank))
                    self.remember_chapter(ch_dir, found)
                continue
            ch = self.find_chapter(ch_dir, act_chapter, chapters)
            if ch is None:
                ch = self.create_chapter(ch_dir, org)
                if ch is None:  # dry run
                    for l in ch_lessons:
                        self.say(f"lesson {key(l)}")
                        for h in homework_of(l):
                            self.say(f"homework {key(h)}")
                        for c in checkins_after(l):
                            self.say(f"check-in {key(c)}")
                    continue
                order.append([ch, []])
            repo_rank.setdefault(ch, len(repo_rank))
            self.remember_chapter(ch_dir, ch)
            acts = next(c[1] for c in order if c[0] == ch)
            mine = repo_acts.setdefault(ch, [])
            prev_act = None
            for lesson in ch_lessons:
                items = ([("lesson", lesson)] + [("homework", h) for h in homework_of(lesson)]
                         + [("checkin", c) for c in checkins_after(lesson)])
                for kind, item in items:
                    uid = page_id(kind, item)
                    if uid and uid in act_id:
                        if act_chapter.get(uid) != ch:  # moved to another chapter in the repo
                            for c in order:
                                if act_id[uid] in c[1]:
                                    c[1].remove(act_id[uid])
                            acts.insert(acts.index(prev_act) + 1 if prev_act in acts else len(acts), act_id[uid])
                            act_chapter[uid] = ch
                            self.log.append(f"{'would move' if self.args.dry_run else 'moved'} {key(item)} "
                                            f"to chapter '{chapters[ch]['name'] if ch in chapters else ch}'")
                        prev_act = act_id[uid]
                        mine.append(act_id[uid])
                        continue
                    if uid:  # in ids.yaml but gone from the site
                        self.log.append(f"WARNING: {key(item)} is in ids.yaml but its page isn't in this course")
                        continue
                    found = self.existing(item, kind, chapters[ch] if ch in chapters else None, act_id)
                    if found:
                        prev_act = act_id[found]
                        mine.append(act_id[found])
                        continue
                    new_id = (self.create_lesson(lesson, ch) if kind == "lesson"
                              else self.create_homework(item, ch, org) if kind == "homework"
                              else self.create_checkin(item, ch, org))
                    if new_id is None:
                        continue
                    acts.insert(acts.index(prev_act) + 1 if prev_act in acts else len(acts), new_id)
                    prev_act = new_id
                    mine.append(new_id)
        # Repo pages go in repo order and repo chapters in repo order. Pages and chapters that
        # only exist on the site (like Credits) keep their spot.
        for c in order:
            want = repo_acts.get(c[0]) or []
            slots = [i for i, a in enumerate(c[1]) if a in want]
            for i, a in zip(slots, sorted((c[1][i] for i in slots), key=want.index)):
                c[1][i] = a
        slots = [i for i, c in enumerate(order) if c[0] in repo_rank]
        ranked = sorted((order[i] for i in slots), key=lambda c: repo_rank[c[0]])
        for i, c in zip(slots, ranked):
            order[i] = c
        if json.dumps(order) != before or (self.made and not self.args.dry_run):
            if self.args.dry_run:
                self.log.append("would put the pages in repo order")
            else:
                self.api.put(f"/chapters/course/course_{cid}/order", {"chapter_order_by_ids": [
                    {"chapter_id": c, "activities_order_by_ids": [{"activity_id": a} for a in acts]}
                    for c, acts in order]})
                self.log.append("put the pages in repo order")
        return self.log

    def remember_chapter(self, ch_dir: Path, chapter: int) -> None:
        if section("chapters").get(key(ch_dir)) != chapter:
            section("chapters")[key(ch_dir)] = chapter
            if not self.args.dry_run:
                write_ids()

    def existing(self, item: Path, kind: str, chapter: dict | None, act_id: dict) -> str | None:
        """A page already on the site with this lesson's name (made by hand): link it, don't duplicate it."""
        if not chapter:
            return None
        taken = {v for sec in SECTION.values() for v in (IDS.get(sec) or {}).values()}
        if kind == "lesson":
            names = {simple(lesson_title(item))}
        elif kind == "checkin":
            names = {simple(build.read_checkin(item)["title"])}
        else:
            title = build.front_matter(item / "prompt.md")[0].get("title") or hw_name(item)
            names = {simple(title), simple(f"{title} (Homework)")}
        for a in chapter["activities"]:
            uid = a["activity_uuid"].removeprefix("activity_")
            is_hw = a["activity_type"] == "TYPE_ASSIGNMENT"
            if uid not in taken and is_hw == (kind != "lesson") and simple(a["name"]) in names:
                section(SECTION[kind])[id_key(kind, item)] = uid
                self.log.append(f"{'would link' if self.args.dry_run else 'linked'} {key(item)} "
                                f"to the page already on the site called '{a['name']}'")
                if not self.args.dry_run:
                    write_ids()
                build.reload_ids() if not self.args.dry_run else None
                return uid
        return None

    def save(self) -> None:
        self.made = True
        write_ids()
        build.reload_ids()

    def create_course(self) -> str | None:
        meta = read_yaml(self.course / "course.yaml")
        name = meta.get("title") or lesson_title(self.course)
        self.say(f"course '{name}' (unpublished)")
        if self.args.dry_run:
            return None
        desc = meta.get("description") or ""
        org = IDS.get("org", 1)
        c = self.api.post(f"/courses/?org_id={org}", form={
            "name": name, "description": desc, "about": desc, "public": "true"})
        section("courses")[self.course.name] = c["course_uuid"].removeprefix("course_")
        self.save()
        return IDS["courses"][self.course.name]

    def find_chapter(self, ch_dir: Path, act_chapter: dict, chapters: dict) -> int | None:
        """The site chapter for this folder: saved in ids.yaml, or the one holding its lessons, or same name."""
        saved = (IDS.get("chapters") or {}).get(key(ch_dir))
        if saved in chapters:
            return saved
        for l in numbered(ch_dir, "lecture.md"):
            uid = (IDS.get("lessons") or {}).get(key(l))
            if uid in act_chapter:
                return act_chapter[uid]
        title = read_yaml(ch_dir / "chapter.yaml").get("title") or lesson_title(ch_dir)
        return next((cid for cid, c in chapters.items() if c["name"] == title), None)

    def create_chapter(self, ch_dir: Path, org: int) -> int | None:
        meta = read_yaml(ch_dir / "chapter.yaml")
        name = meta.get("title") or lesson_title(ch_dir)
        self.say(f"chapter '{name}'")
        if self.args.dry_run:
            return None
        c = self.api.post("/chapters/", {"name": name, "description": meta.get("description") or "",
                                         "org_id": org, "course_id": self.course_id})
        self.made = True
        return c["id"]

    def create_lesson(self, lesson: Path, chapter: int) -> int | None:
        self.say(f"lesson {key(lesson)}")
        if self.args.dry_run:
            return None
        a = self.api.post("/activities/", {
            "name": lesson_title(lesson), "chapter_id": chapter, "activity_type": "TYPE_DYNAMIC",
            "activity_sub_type": "SUBTYPE_DYNAMIC_PAGE", "content": {"type": "doc", "content": []},
            "published": not self.args.draft})
        section("lessons")[key(lesson)] = a["activity_uuid"].removeprefix("activity_")
        CREATED.add(section("lessons")[key(lesson)])
        self.save()
        return a["id"]

    def create_homework(self, ex: Path, chapter: int, org: int) -> int | None:
        self.say(f"homework {key(ex)}")
        if self.args.dry_run:
            return None
        hw = build.build_homework(ex)
        a = self.create_assignment(f"{hw['title']} (Homework)", hw["assignment_description"], [hw["task"]],
                                   chapter, org, auto_grading=False)
        section("homework")[hw_name(ex)] = a["activity_uuid"].removeprefix("activity_")
        CREATED.add(section("homework")[hw_name(ex)])
        self.save()
        return a["id"]

    def create_checkin(self, path: Path, chapter: int, org: int) -> int | None:
        self.say(f"check-in {key(path)}")
        if self.args.dry_run:
            return None
        c = build.build_checkin(path)
        a = self.create_assignment(c["title"], c["assignment_description"], c["tasks"], chapter, org,
                                   auto_grading=True)
        section("checkins")[key(path)] = a["activity_uuid"].removeprefix("activity_")
        CREATED.add(section("checkins")[key(path)])
        self.save()
        return a["id"]

    def create_assignment(self, title: str, description: str, tasks: list[dict], chapter: int, org: int,
                          auto_grading: bool) -> dict:
        a = self.api.post("/activities/", {
            "name": title, "chapter_id": chapter, "activity_type": "TYPE_ASSIGNMENT",
            "activity_sub_type": "SUBTYPE_ASSIGNMENT_ANY", "content": {}, "published": not self.args.draft})
        asg = self.api.post("/assignments/", {
            "title": title, "description": description, "due_date": None,
            "grading_type": "PERCENTAGE", "ungraded": False, "auto_grading": auto_grading,
            "anti_copy_paste": False, "show_correct_answers": False, "allow_retries": False,
            "max_retries": 0, "org_id": org, "course_id": self.course_id, "chapter_id": chapter,
            "activity_id": a["id"]})
        for task in tasks:
            self.api.post(f"/assignments/{asg['assignment_uuid']}/tasks", task)
        if not self.args.draft:
            self.api.put(f"/assignments/{asg['assignment_uuid']}", {"published": True})
        return a


# ----------------------------------------------------------------- publish ---

def publish_lesson(api: Api, folder: Path, act: str, args) -> str:
    built = build.build_lesson(folder)
    path = f"/activities/activity_{act}"
    live = (api.get(path) or {}).get("content") or {}
    slots = images(live, include_notes=True)
    imgs = [node for node in slots if node.get("type") == "blockImage"]
    sources = built["images"]
    need = len(sources)
    pending = len(slots) - len(imgs)
    if pending and need:
        return (
            f"SKIPPED: waiting for images. Replace the {pending} upload note(s) with images "
            "in the editor, then run this again"
        )
    add_notes = need > 0 and not imgs
    if need != len(imgs) and not add_notes:
        if not args.force:
            return (
                f"SKIPPED: the page has {len(imgs)} image(s), the markdown has {need}"
            )
        if need > len(imgs):
            return (
                "SKIPPED: not enough images on the page to fill the markdown's images"
            )
    extra = node_types(live) - node_types(built["content"]) - {"blockImage", None}
    if extra and not args.force:
        return f"SKIPPED: the page has blocks that aren't in the markdown ({', '.join(sorted(extra))})"
    content = fill_images(
        built["content"], [image_note(src) for src in sources] if add_notes else imgs
    )
    if same(trimmed(content), trimmed(live)):
        if not args.dry_run and STATE.get(act) != fingerprint(trimmed(live)):
            remember(act, trimmed(live))
        return "up to date"
    diff = changes(page_text(live), page_text(content))
    state = STATE.get(act)
    # Older pages only recorded a waiting flag and used the page text to check for edits.
    added_images = not add_notes and (
        (state == WAITING and page_text(live) == page_text(content))
        or (
            (state or "").startswith(WAITING + ":")
            and state == waiting_state(live, sources)
        )
    )
    empty_image_page = add_notes and not live.get("content")
    if not (empty_image_page or added_images or args.force) and edited_on_site(
        act, trimmed(live)
    ):
        why = (
            "it changed on the site since the last publish"
            if act in STATE
            else "it hasn't been published from the repo yet, so it might have edits from the site"
        )
        return (
            f"SKIPPED: {why}. Copy the site's changes into the repo, or use --force to replace them "
            f"(- site, + repo):\n{diff}"
        )
    if args.dry_run:
        if add_notes:
            return f"would add {need} image upload note(s) ({', '.join(sources)}); page changes (- site, + repo):\n{diff}"
        return f"would update (- site, + repo):\n{diff}"
    api.put(path, {"content": content})
    if add_notes:
        STATE[act] = waiting_state(content, sources)
        write_state()
        return (
            f"filled in with {need} image upload note(s) ({', '.join(sources)}); "
            "replace them in the editor, then publish again"
        )
    remember(act, trimmed((api.get(path) or {}).get("content") or {}))
    return "updated"


def assignment_snapshot(api: Api, act: str) -> tuple[dict, list[dict], dict]:
    asg = api.get(f"/assignments/activity/activity_{act}")
    live = sorted(api.get(f"/assignments/{asg['assignment_uuid']}/tasks") or [], key=lambda t: t.get("order") or 0)
    snap = {"description": asg.get("description"),
            "tasks": [{k: t.get(k) for k in ("title", "description", "hint", "assignment_type", "contents",
                                              "max_grade_value")} for t in live]}
    return asg, live, snap


def sync_assignment(api: Api, act: str, description: str, tasks: list[dict], args) -> str:
    asg, live, snap = assignment_snapshot(api, act)
    a_uuid = asg["assignment_uuid"]
    if len(live) > len(tasks) and not args.force:
        return f"SKIPPED: the assignment has {len(live)} tasks, the repo has {len(tasks)}"
    up_to_date = asg.get("description") == description and len(live) == len(tasks) and \
        all(covers(live[i], want) for i, want in enumerate(tasks))
    if up_to_date:
        if not args.dry_run and STATE.get(act) != fingerprint(snap):
            remember(act, snap)
        return "up to date"
    if edited_on_site(act, snap) and not args.force:
        why = ("it changed on the site since the last publish" if act in STATE
               else "it hasn't been published from the repo yet, so it might have edits from the site")
        return f"SKIPPED: {why}. Copy the site's changes into the repo, or use --force to replace them."
    changes = []
    if asg.get("description") != description:
        changes.append("instructions")
        if not args.dry_run:
            api.put(f"/assignments/{a_uuid}", {"description": description})
    for i, want in enumerate(tasks):
        if i < len(live):
            if not covers(live[i], want):
                changes.append(f"task {i + 1}")
                if not args.dry_run:
                    api.put(f"/assignments/{a_uuid}/tasks/{live[i]['assignment_task_uuid']}", want)
        else:
            changes.append(f"new task {i + 1}")
            if not args.dry_run:
                api.post(f"/assignments/{a_uuid}/tasks", want)
    if not args.dry_run:
        remember(act, assignment_snapshot(api, act)[2])
    return ("would update " if args.dry_run else "updated ") + ", ".join(changes)


def publish_homework(api: Api, folder: Path, act: str, args) -> str:
    hw = build.build_homework(folder)
    return sync_assignment(api, act, hw["assignment_description"], [hw["task"]], args)


def publish_checkin(api: Api, path: Path, act: str, args) -> str:
    c = build.build_checkin(path)
    return sync_assignment(api, act, c["assignment_description"], c["tasks"], args)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", type=Path,
                    help="only these course / chapter / lesson / homework folders (default: every course on the site)")
    ap.add_argument("--dry-run", action="store_true", help="check what would change without uploading")
    ap.add_argument("--force", action="store_true", help="skip the safety checks")
    ap.add_argument("--draft", action="store_true",
                    help="make new lessons, homework and check-ins unpublished (pages already on the site stay as they are)")
    args = ap.parse_args()

    on_site = set(IDS.get("courses") or {})
    courses = numbered(COURSES, "course.yaml")
    wanted = [p.resolve() for p in args.paths]
    for p in wanted:
        if not p.is_dir() or COURSES not in p.parents:
            sys.exit(f"Not a folder under courses/: {p}")

    def under(path: Path) -> bool:  # path is one of the named folders, or inside one
        return not wanted or any(path == w or w in path.parents for w in wanted)

    plan: dict[Path, tuple[list[Path], list[Path], list[Path]]] = {}  # course -> (lessons, homework, check-ins)
    for course in courses:
        if wanted and not any(course == w or course in w.parents for w in wanted):
            continue
        if course.name not in on_site:
            if course not in wanted:
                if wanted:
                    sys.exit(f"{key(course)} isn't on the site yet. To create it, run: "
                             f"ccm publish courses/{course.name}")
                show("course", course.name, "not on the site (to create it: "
                     f"ccm publish courses/{course.name})")
                continue
        lessons, homework, checkins = [], [], []
        for ch in numbered(course, "chapter.yaml"):
            for lesson in numbered(ch, "lecture.md"):
                if under(lesson):
                    lessons.append(lesson)
                homework += [h for h in homework_of(lesson) if under(h)]
                checkins += [c for c in checkins_after(lesson) if under(c)]
        plan[course] = (lessons, homework, checkins)

    api = Api(token())
    problems = 0
    with Spinner() as spin:
        for course, (lessons, homework, checkins) in plan.items():
            # create anything missing (lessons named on their own still get their homework created)
            parents = {h.parent.parent for h in homework} | {course / build.read_checkin(c)["after"] for c in checkins}
            spin.update(f"Checking {course.name} on the site...")
            for line in Creator(api, course, args).run(sorted(set(lessons) | parents)):
                problems += line.startswith("WARNING")
                show("create", "", line)
            for kind, items, fn in (("lesson", lessons, publish_lesson), ("homework", homework, publish_homework),
                                    ("checkin", checkins, publish_checkin)):
                for folder in items:
                    act = page_id(kind, folder)
                    if not act:
                        continue  # only happens on a dry run: it would be created above
                    spin.update(f"{'Checking' if args.dry_run else 'Publishing'} {key(folder)}...")
                    result = fn(api, folder, act, args)
                    problems += result.startswith("SKIPPED")
                    show(kind, key(folder), result)
    names = {"32": "changed", "33": "would change", "2": "up to date", "1;31": "need you"}
    print("\n" + "   ".join(paint(c, f"{COUNTS[c]} {n}") for c, n in names.items() if COUNTS.get(c)))
    if problems:
        print(paint("1;31", f"{problems} problem(s). Fix them, or rerun with --force if you're sure."))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
