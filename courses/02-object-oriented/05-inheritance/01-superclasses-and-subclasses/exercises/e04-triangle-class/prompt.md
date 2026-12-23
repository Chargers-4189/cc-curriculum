---
title: "Triangle Class"
type: homework
difficulty: medium
---

`GeometricObject` and `main` are already written. A `GeometricObject` has a `color` (it starts as `"white"`) and a `filled` flag, with getters and setters. Write `Triangle`, a subclass of `GeometricObject`:

- Three **private** `double` sides: `side1`, `side2` and `side3`. Each one starts at `1.0`
- A no-arg constructor that makes the default triangle (all sides 1.0)
- A constructor that takes the three sides
- `getSide1()`, `getSide2()` and `getSide3()`
- `getPerimeter()`, which returns the sum of the three sides
- `getArea()`, which returns the area using the formula below

Use the inherited getters and setters for `color` and `filled`.

To get the area from three sides, first find `s`, half the perimeter. Then:

```
area = √(s × (s − side1) × (s − side2) × (s − side3))
```

`Math.sqrt(x)` gives you the square root of `x`.

A sample run (the user types `3 4 5`, `red` and `true`):

```
Enter three sides: 3 4 5
Enter a color: red
Filled? (true or false): true
Sides: 3.0, 4.0, 5.0
Area: 6.00
Perimeter: 12.00
Color: red
Filled: true
A default triangle is white with area 0.43
```

**Hints:**
- `color` is private in `GeometricObject`. `main` uses the inherited `setColor` and `getColor` for you.
- `getArea()` can call `getPerimeter()`.

*Adapted from Programming Exercise 11.1 in Introduction to Java Programming (Liang).*

## In Labs

Download it, write your code in `Main.java`, and check it:

```bash
ccm get triangle-class
cd triangle-class
ccm test
```

When it works, copy **all** of `Main.java` into the assignment on Charging Courses and hand it in.
