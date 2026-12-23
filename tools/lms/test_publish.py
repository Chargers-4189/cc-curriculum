import json
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import publish as P
import pull


class LessonImageUpdates(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.lesson = Path(scratch.name)
        self.lecture = self.lesson / "lecture.md"
        self.act = "test-lesson"
        self.path = f"/activities/activity_{self.act}"
        self.sources = ["assets/first.png", "assets/second.png"]
        self.activity = {
            "content": self.build("Original draft", sources=[])["content"],
            "published": False,
        }
        self.writes = []
        self.state = {self.act: P.fingerprint(self.activity["content"])}
        self.state_file = self.lesson / "published.json"
        self.enterContext(patch.object(P, "STATE", self.state))
        self.enterContext(patch.object(P, "STATE_FILE", self.state_file))
        self.built = self.build("Draft with diagrams")

    def build(self, text, *, sources=None):
        # Use the real Markdown builder without requiring a course tree or site IDs.
        sources = self.sources if sources is None else sources
        links = "\n\n".join(f"![Diagram]({src})" for src in sources)
        self.lecture.write_text(f"{text}\n\n{links}\n", encoding="utf-8")
        builder = P.build.Builder(self.lesson)
        blocks, _ = builder.blocks(
            builder.md.parse(self.lecture.read_text(encoding="utf-8"))
        )
        return {"images": builder.images, "content": {"type": "doc", "content": blocks}}

    def get(self, path):
        self.assertEqual(path, self.path)
        return deepcopy(self.activity)

    def put(self, path, fields):
        self.assertEqual(path, self.path)
        self.assertEqual(set(fields), {"content"})
        self.writes.append(deepcopy(fields))
        self.activity.update(fields)

    def publish(self, *, dry_run=False):
        args = SimpleNamespace(dry_run=dry_run, force=False)
        with patch.object(P.build, "build_lesson", return_value=deepcopy(self.built)):
            return P.publish_lesson(self, self.lesson, self.act, args)

    def upload(self, count):
        content = deepcopy(self.built["content"])
        replacements = [
            P.image_node({"url": src}) if i < count else P.image_note(src)
            for i, src in enumerate(self.sources)
        ]
        self.activity["content"] = P.fill_images(content, replacements)

    def test_notes_are_added_to_existing_drafts_and_dry_run_does_not_write(self):
        result = self.publish(dry_run=True)
        self.assertIn("would add 2 image upload note(s)", result)
        self.assertIn(self.sources[0], result)
        self.assertEqual(self.writes, [])
        self.assertFalse(self.state_file.exists())

        self.assertIn("filled in with 2 image upload note(s)", self.publish())
        self.assertFalse(self.activity["published"])
        self.assertEqual(
            P.images(self.activity["content"], include_notes=True),
            [P.image_note(src) for src in self.sources],
        )
        self.assertEqual(json.loads(self.state_file.read_text()), self.state)

    def test_partial_upload_preserves_images_and_pending_notes(self):
        self.publish()
        self.upload(1)
        self.assertIn("Replace the 1 upload note(s)", self.publish())
        self.assertEqual(len(self.writes), 1)
        text, warnings = pull.to_markdown(self.lesson, self.activity["content"])
        self.assertEqual(warnings, [])
        for src in self.sources:
            self.assertIn(f"![Diagram]({src})", text)
        self.assertNotIn("Add the image", text)

    def test_completed_upload_allows_new_repo_text(self):
        self.publish()
        self.upload(2)
        self.built = self.build("Edited in the repo while the images were pending")
        self.assertEqual(self.publish(), "updated")
        self.assertEqual(
            P.images(self.activity["content"]),
            [P.image_node({"url": src}) for src in self.sources],
        )
        self.assertEqual(self.state[self.act], P.fingerprint(self.activity["content"]))

    def test_staging_skips_site_edits_or_unknown_pages(self):
        self.activity["content"]["content"][0] = P.build.para(
            P.build.text("Edited on the site")
        )
        self.assertIn("changed on the site", self.publish())
        self.state.clear()
        self.assertIn("hasn't been published from the repo", self.publish())
        self.assertEqual(self.writes, [])

    def test_completed_upload_does_not_hide_site_edits(self):
        self.publish()
        self.upload(2)
        self.activity["content"]["content"][0] = P.build.para(
            P.build.text("Edited on the site")
        )
        self.assertIn("changed on the site", self.publish())
        self.assertEqual(len(self.writes), 1)

    def test_existing_images_with_different_count_are_not_reassigned(self):
        self.activity["content"]["content"].append(P.image_node({"url": "existing"}))
        self.state[self.act] = P.fingerprint(self.activity["content"])
        self.assertIn("the page has 1 image(s), the markdown has 2", self.publish())
        self.assertEqual(self.writes, [])
