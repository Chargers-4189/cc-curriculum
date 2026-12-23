---
title: "Print a Point"
type: practice
difficulty: easy
---

`Point` already has an `x`, a `y`, a constructor and `move`. Run `main` as written. Each point prints something like `Point@1dbd16a6`.

Override `toString()` in `Point` so a point prints as its coordinates in parentheses, like `(3, 4)`.

```
(0, 0)
Drive to (3, 4)
The goal moved to (2, 6)
Path: [(0, 0), (1, 3), (2, 6)]
```

**Hints:**
- Use `public String toString()` and **return** the text. Let `main` print it.
- Put `@Override` above it.

## In Labs

Prefer to work in Charging Courses Labs? Download it, write your code in `Main.java`, and check it:

```bash
ccm get print-a-point
cd print-a-point
ccm test
```
