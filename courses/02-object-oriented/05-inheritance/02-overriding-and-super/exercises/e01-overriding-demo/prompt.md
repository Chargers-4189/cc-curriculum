---
title: "Overriding and super (Follow Along)"
type: follow-along
---

Follow along with the lesson in `ShapeTester.java` and the shape classes. These are the shapes from Superclasses and Subclasses, plus a new `Amoeba`. Each section of the lesson has matching `// --- Section ---` comments.

1. Make `Amoeba` override `rotate()` and `playSound()`.
2. Add `@Override`, then misspell a method name and read the error.
3. Write `describe()` in `Shape`, and override it in `Circle` using `super.describe()`.
4. Try making an overriding method `private`, and read the error.
5. Overload `setSize` with a version that takes one number.
6. Give `Shape` a constructor, read the errors, and fix each subclass with `super(...)`.
7. Make `getName()` final, then try to override it.

## In Labs

```bash
ccm get overriding-demo
cd overriding-demo
```

Run `ShapeTester` with the Run button, or:

```bash
javac *.java
java ShapeTester
```
