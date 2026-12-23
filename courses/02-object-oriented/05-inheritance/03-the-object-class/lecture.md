> **Objectives**
> - Explain why `Object` is at the top of the inheritance tree, and name methods objects get from it
> - Override `toString()` so objects print something useful
> - Tell the difference between `==` and `.equals()` for objects
> - Override `equals` so two objects with the same values count as equal
>
> **Prerequisites:** [Overriding and super](../02-overriding-and-super/lecture.md) and [Array Lists](../../04-working-with-objects/03-array-lists/lecture.md)

*Parts of this lesson are adapted from Introduction to Java Programming (Liang), 11.6 and 11.10, and Head First Java (Sierra, Bates & Gee), Chapters 8 and 9.*

*Memory diagrams made with the [CS1302 Code Visualizer](https://github.com/cs1302uga/cs1302-code-visualizer) (Livengood & Cotterell).*

## Follow Along

In Charging Courses Labs, run `ccm get object-class-demo`. Work in `ObjectTester.java` and finish `Robot.java`. Write each section's code under its matching `// --- Section ---` comment, and run `ObjectTester` as you go.

## Every Class Extends Object

Here's our `Robot`. There's no `extends` in the class declaration:

```java
public class Robot {
    private String name;
    private int teamNumber;

    public Robot(String name, int teamNumber) {
        this.name = name;
        this.teamNumber = teamNumber;
    }

    public String getName() {
        return name;
    }

    public int getTeamNumber() {
        return teamNumber;
    }
}
```

So why does this work?

```java
Robot bolt = new Robot("Bolt", 254);
System.out.println(bolt.getClass());   // class Robot
```

`Robot` inherits `getClass()` from **`Object`**. For a class like `Robot` with no `extends` clause, Java uses `Object` as its superclass. These two declarations mean the same thing:

```java
public class Robot { ... }
public class Robot extends Object { ... }
```

Follow the chain from `Square` to `Shape` and you still end up at `Object`. `Object` is the root: it has no superclass. A `Robot`, a `String` and an `ArrayList` are all objects.

That's where the `super()` chain from Overriding and super ends: `Object`'s constructor is the last one called and the first one to finish.

Every object gets a few methods from `Object`. The two we'll use the most are:

- `toString()`: gives back a `String` that describes the object
- `equals(Object o)`: says whether another object is equal to this one

## toString

Print a robot. What do you think shows up?

```java
System.out.println(bolt);
```

```
Robot@7ad041f3
```

When you pass `bolt` to `println`, Java uses `bolt.toString()` to get the text to print. Here `Robot` uses the version from `Object`: the class name, an `@`, and a **hash code** in hexadecimal. The number may differ when you run the program. It doesn't show the robot's name or team number.

So **override** it:

```java
@Override
public String toString() {
    return name + " (team " + teamNumber + ")";
}
```

```java
System.out.println(bolt);                // Bolt (team 254)
System.out.println("Up next: " + bolt);  // Up next: Bolt (team 254)
```

Joining an object onto a `String` with `+` calls `toString()` too. It has to be exactly `public String toString()`, with no parameters. Use `@Override` so the compiler catches a typo like `tostring()`.

The same thing happens when you print an `ArrayList` of robots. The list puts brackets around its items and uses each robot's `toString()` for the text:

```java
System.out.println(team);   // [Bolt (team 254), Volt (team 254)]
```

Without our `toString()`, that would be `[Robot@7ad041f3, Robot@7344699f]`.

> [!WARNING]
> **Try it:** print `bolt` before you write `toString()`, then again after.

## == and equals

Back in Fundamentals, we said to compare Strings with `.equals()`, not `==`, and that we'd find out why. Here's why:

```java
String a = "FRC";
String b = new String("FRC");
System.out.println(a == b);        // ?
System.out.println(a.equals(b));   // ?
```

It prints `false`, then `true`.

Think back to the remote controls from Object Variables. `new String("FRC")` makes a **new** object. Now `a` and `b` point to two different strings with the same letters.

- **`==`** on references asks: **are these the same object?** It compares the references
- **`.equals()`** asks: **do these objects have the same value?** Each class decides what that means

`String` overrides `equals` to check the letters, so `a.equals(b)` is `true`.

> [!INFO]
> Identical string literals share a `String` object, so `"FRC" == "FRC"` is `true`. A string you read from `Scanner` can have the same letters and still be a different object. Use `.equals()` to compare the letters.

## Writing equals

What about our robots?

```java
Robot bolt = new Robot("Bolt", 254);
Robot bolt2 = new Robot("Bolt", 254);
System.out.println(bolt == bolt2);        // false
System.out.println(bolt.equals(bolt2));   // ?
```

![Two arrows lead from bolt and bolt2 to separate Robot objects. Both have name Bolt and teamNumber 254.](assets/map-equal-robots.png)

Follow `bolt` and `bolt2` to their targets. The two `new` calls made two `Robot` objects. Their field values match, but the arrows point to different boxes. The numbers after `Robot@` label the objects in this map. They aren't memory addresses.

`bolt.equals(bolt2)` also returns `false`. `Robot` inherited `equals` from `Object`, and `Object`'s version is just:

```java
public boolean equals(Object obj) {
    return this == obj;
}
```

By default, the two references have to point to the same object. Let's give `Robot` its own rule: two robots are equal if their names and team numbers match.

```java
@Override
public boolean equals(Object o) {
    if (o instanceof Robot other) {
        return name.equals(other.name) && teamNumber == other.teamNumber;
    }
    return false;
}
```

Line by line:

- Keep the parameter type **`Object`**, the type in the method we're overriding. This lets us handle a call like `bolt.equals("Bolt")`
- `o instanceof Robot other` asks **is `o` a `Robot`?** If it is, we can use it as `other` inside the `if`. We'll break down that pattern in Casting and instanceof
- Compare the name with `.equals()` and the team number with `==`
- Return `false` if `o` isn't a robot

Why can we read `other.name` if `name` is private? We're inside the `Robot` class. Code in `Robot` can read the private fields of any `Robot` object.

```java
System.out.println(bolt.equals(bolt2));           // true
System.out.println(bolt.equals(new Robot("Volt", 254)));   // false
System.out.println(bolt.equals("Bolt"));          // false
```

Watch out for `equals(Robot other)`. Changing the parameter type **overloads** `equals`. Java code that calls `equals(Object)` still gets the inherited version. `@Override` catches the mistake:

```
error: equals(Robot) in Robot does not override or implement a method from a supertype
```

## Why equals Matters

A lot of Java's own code calls `equals` for you. `ArrayList`'s `contains`, `indexOf` and `remove(Object)` all use it to find items:

```java
ArrayList<Robot> team = new ArrayList<>();
team.add(bolt);
team.add(new Robot("Volt", 254));

System.out.println(team.contains(new Robot("Volt", 254)));   // ?
```

With `Object`'s `equals`, `contains` returns `false`: the new robot is a different object. With our override, `contains` returns `true` because the name and team number match. For Volt, `indexOf` now returns `1` rather than `-1`. The same rule lets `remove(new Robot("Bolt", 254))` find and remove Bolt.

> [!WARNING]
> **Try it:** run the `contains` and `indexOf` lines before and after you write `equals`.

## Review Quiz

[The Object Class Quiz](quiz/review.csv)

## Practice

Write your code in each editor and click **Test Run** until every test passes. (Or `ccm get` it and work in Labs.)

### 1. Print a Point

[Print a Point](exercises/e02-print-a-point/prompt.md)

### 2. Matching Cards

[Matching Cards](exercises/e03-matching-cards/prompt.md)

## Homework

### School Directory

[School Directory](exercises/e04-school-directory/prompt.md)

## Readings

### Further

- Introduction to Java Programming (Liang), 11.6: The Object Class and Its toString() Method
- Introduction to Java Programming (Liang), 11.10: The Object's equals Method
- Head First Java (Sierra, Bates & Gee), Chapter 8: "the ultimate superclass: Object" (pp. 210 to 211)
- [Oracle Java Tutorials: Object as a Superclass](https://docs.oracle.com/javase/tutorial/java/IandI/objectclass.html)
