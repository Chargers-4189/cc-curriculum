---
title: "Superclasses and Subclasses (Follow Along)"
type: follow-along
---

Follow along with the lesson in `ShapeTester.java` and the shape classes. Each section of the lesson has matching `// --- Section ---` comments.

1. Run `ShapeTester` and look for the code that's written three times.
2. Put the shared code in `Shape`, then add `extends Shape` to each of the three shape classes.
3. Try using `width` directly in `Circle`, and read the error.
4. Add `getRadius()` to `Circle` only.
5. Label each pair at the bottom of `ShapeTester` as IS-A, HAS-A, or neither.

## In Labs

```bash
ccm get inheritance-demo
cd inheritance-demo
```

Run `ShapeTester` with the Run button, or:

```bash
javac *.java
java ShapeTester
```
