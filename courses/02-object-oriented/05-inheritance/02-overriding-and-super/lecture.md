> **Objectives**
> - Override an inherited method, and mark it with `@Override`
> - Call the superclass's version of a method with `super.`
> - Follow the rules for overriding, and tell overriding apart from overloading
> - Write subclass constructors that call `super(...)`, and explain the order constructors run in
> - Use `protected` and `final` on methods and classes
>
> **Prerequisites:** [Superclasses and Subclasses](../01-superclasses-and-subclasses/lecture.md)

*Parts of this lesson are adapted from Head First Java (Sierra, Bates & Gee), Chapters 7 and 9, and Introduction to Java Programming (Liang), 11.3 to 11.5, 11.14 and 11.15.*

*Memory diagrams made with the [CS1302 Code Visualizer](https://github.com/cs1302uga/cs1302-code-visualizer) (Livengood & Cotterell).*

## Follow Along

In Charging Courses Labs, run `ccm get overriding-demo`. Keep working with `ShapeTester.java` and the shape classes, including the new `Amoeba.java`. Write each section's code under its matching `// --- Section ---` comment, and run `ShapeTester` as you go.

## Overriding a Method

Back to Shape Wars, Spec Change 2: the amoeba doesn't rotate around its center like the other shapes. It rotates around a point at one end, (0, 10). And it plays an `.mp3`, not a `.wav`.

An amoeba is a shape, so it should extend `Shape`. But then it inherits the wrong `rotate()` and `playSound()`. So the amoeba writes its **own** versions:

```java
public class Amoeba extends Shape {
    private double xPoint = 0;
    private double yPoint = 10;

    public Amoeba() {
        setName("amoeba");
        setSize(35, 20);
    }

    public void rotate() {
        System.out.println("Rotating the amoeba 360 degrees around ("
                + xPoint + ", " + yPoint + ")");
    }

    public void playSound() {
        System.out.println("Playing amoeba.mp3");
    }
}
```

```java
square.rotate();
amoeba.rotate();
```

What prints?

```
Rotating the square 360 degrees around (25.0, 25.0)
Rotating the amoeba 360 degrees around (0.0, 10.0)
```

When a subclass writes its own version of an inherited instance method with the same name and parameters, it **overrides** that method. A square uses the `rotate()` it inherits from `Shape`. An amoeba uses the version in `Amoeba`.

When you call a method on an object, Java starts looking in the object's own class. If the method isn't there, it goes up to the superclass, then that class's superclass, until it finds it. Head First Java puts it this way: **the lowest one wins.** For a `Wolf` that extends `Canine` that extends `Animal`:

```java
Wolf w = new Wolf();
w.makeNoise();   // Wolf's version (Wolf overrides it)
w.roam();        // Canine's version (Wolf doesn't, Canine does)
w.sleep();       // Animal's version (nobody overrides it)
```

Notice we didn't touch `Shape`, `Square`, `Circle` or `Triangle` to add the amoeba. That's the point Team B made in Shape Wars.

## @Override

Say we make a typo:

```java
public void playsound() {
    System.out.println("Playing amoeba.mp3");
}
```

The code compiles, but the amoeba plays `amoeba.wav`. Why?

Java sees `playsound` with a lowercase `s` as a separate method. The call to `playSound()` still runs the version from `Shape`.

Put **`@Override`** on the line above any method you mean to override:

```java
@Override
public void playsound() {
    System.out.println("Playing amoeba.mp3");
}
```

```
error: playsound() in Amoeba does not override or implement a method from a supertype
```

`@Override` tells the compiler "this is supposed to override something." If it doesn't, you get an error instead of a bug. Use it every time you override.

> [!WARNING]
> **Try it:** put `@Override` on both of `Amoeba`'s methods. Then misspell `playSound`, read the error, and fix it.

## Calling the Superclass Version

You can keep what the superclass's method does and add to it. Add a `describe()` method to `Shape`:

```java
public String describe() {
    return name + " (" + width + " x " + height + ")";
}
```

A circle should also show its radius. We could copy that code into `Circle`, but then we're back to duplicate code. Instead, call `Shape`'s version with **`super.`**:

```java
@Override
public String describe() {
    return super.describe() + ", radius " + getRadius();
}
```

```java
System.out.println(square.describe());   // square (50.0 x 50.0)
System.out.println(circle.describe());   // circle (40.0 x 40.0), radius 20.0
```

`super.describe()` runs `Shape`'s version. If you leave off `super.`, `Circle.describe()` calls itself until Java throws a `StackOverflowError`.

`super` only goes up **one** level. There's no `super.super.describe()`.

## Rules for Overriding

Code that uses a `Shape` expects `playSound()` to take no arguments and be `public`. An override has to keep that promise:

1. **Same name and same parameters.** Change the parameters and it isn't an override anymore (see the next section)
2. **Same return type** (or a subclass of it)
3. **It can't be less accessible.** A `public` method has to stay `public`

```java
@Override
private void playSound() { ... }
```

```
error: playSound() in Amoeba cannot override playSound() in Shape
  attempting to assign weaker access privileges; was public
```

Some methods can't be overridden at all:

- **private** methods, since the subclass can't see them. If a subclass writes a method with the same name, it's a separate method
- **static** methods, since they belong to a class, not an object

> [!WARNING]
> **Try it:** make `Amoeba`'s `playSound()` private and read the error. Then put `public` back.

## Overriding vs Overloading

In Constructors, you gave one class multiple constructors by changing the parameters. **Overloading** works the same way with methods: same name, **different parameters**. Here's an overloaded `setSize` in `Shape`:

```java
public void setSize(double width, double height) {
    this.width = width;
    this.height = height;
}

public void setSize(double side) {
    setSize(side, side);
}
```

```java
triangle.setSize(10);       // setSize(double side)
triangle.setSize(60, 30);   // setSize(double width, double height)
```

Java picks the one whose parameters match.

| | Overriding | Overloading |
|---|---|---|
| Name | Same | Same |
| Parameters | Same | Different |
| Where | In a subclass | In the same class or a subclass |
| What it does | Replaces the inherited version | Adds another version |

Here's a tricky one from Liang. `B` has `p(double i)`, and `A extends B`:

```java
class B {
    public void p(double i) {
        System.out.println(i * 2);
    }
}

class A extends B {
    public void p(int i) {
        System.out.println(i);
    }
}
```

```java
A a = new A();
a.p(10);     // ?
a.p(10.0);   // ?
```

`p(int i)` **overloads** `p` because it takes a different type. `a.p(10)` calls `A`'s `int` version and prints `10`. `a.p(10.0)` calls the inherited `double` version and prints `20.0`. If `A` used `p(double i)` instead, it would override `B`'s method, and both calls would print `10.0`.

## Constructors and super

Each shape calls `setName` and `setSize` in its own constructor. Since every shape needs a name and size, let `Shape`'s constructor take care of both:

```java
public Shape(String name, double width, double height) {
    this.name = name;
    this.width = width;
    this.height = height;
}
```

Compile it. Every subclass breaks:

```
error: constructor Shape in class Shape cannot be applied to given types;
    public Square() {
                    ^
  required: String,double,double
  found:    no arguments
```

The error points at `Square`'s constructor. Where did the call to `Shape()` come from?

**The superclass gets initialized first.** When you make a `Square`, the `Shape` constructor has to initialize the fields that `Shape` owns. Here, the compiler adds a call to `Shape`'s no-arg constructor for you:

```java
public Square() {
    super();   // the compiler adds this
    setName("square");
    setSize(50, 50);
}
```

**`super()`** calls the superclass's no-arg constructor. `Shape` used to have one (the default constructor). Now it doesn't, because we wrote one that takes three arguments. So we have to call that one ourselves and pass the arguments up:

```java
public Square() {
    super("square", 50, 50);
}
```

`super(...)` with arguments calls the matching superclass constructor. `Square` can't set `name` itself, since it's private in `Shape`, so it hands it up to the part of the object that can.

Two rules:

- In Java 17, put `super(...)` **first** in the constructor
- Constructors aren't inherited. `new Square("big", 100, 100)` doesn't work unless `Square` has a constructor like that

> [!WARNING]
> **Try it:** add the `Shape` constructor and read the errors. Then fix `Square`, `Circle`, `Triangle` and `Amoeba` with `super(...)`, and delete `setName` from `Shape`, since nothing needs it anymore.

Trace `Square square = new Square();`. Java creates one `Square` object. `Square()` calls `Shape(...)`, and `Shape(...)` calls `Object()`. The constructors finish in reverse order.

![Constructor order: create one Square, start Square(), call Shape(...), run Object(), finish Shape(...) and Square(), then assign square](assets/diagram-square-constructor-order.png)

**While `Shape(...)` is running:** `Shape` has just set the fields. Follow both `this` arrows. Do they point to the same object? Does `main` have a value for `square` yet?

![The Shape and Square constructor frames both point to Square@70 through this. The main frame has no value for square yet.](assets/map-inside-shape-constructor.png)

**After `Square()` finishes:** the constructor calls are off the stack. Now `main` has `square`, which points to that same object. `Square@70` is a label for the object in both maps. The number isn't a memory address.

![After construction, square in main points to the same Square@70, with name square and width and height both 50.0](assets/map-after-square-constructor.png)

Try the same trace with Head First Java's `Hippo` example:

```java
public class Animal {
    public Animal() {
        System.out.println("Making an Animal");
    }
}

public class Hippo extends Animal {
    public Hippo() {
        System.out.println("Making a Hippo");
    }
}
```

```java
System.out.println("Starting...");
Hippo h = new Hippo();
```

Predict the output, then run it.

```
Starting...
Making an Animal
Making a Hippo
```

`Hippo()` starts first and calls `super()`. `Animal()` finishes before `Hippo()` prints its line. This is called **constructor chaining**. `Animal` also calls `super()`, which runs the constructor of [the Object class](../03-the-object-class/lecture.md).

## protected and final

You've used `public` and `private`. There's a level in between: **`protected`** means the class itself and its subclasses can use it (and so can other classes in the same package).

```java
public class Shape {
    protected double width;   // subclasses can use width directly
}
```

Keep instance variables `private` and use getters when a subclass needs to read them. That way `Shape` stays in charge of its own fields. Use `protected` for methods you want subclasses to use without making those methods `public`.

Back in Static and Final we said `final` means something different on methods and classes. Here it is:

- A **`final` method** can't be overridden
- A **`final` class** can't be extended

```java
public final String getName() {
    return name;
}
```

```
error: getName() in Square cannot override getName() in Shape
  overridden method is final
```

Use `final` when changing the method would break things. Java's own `String` and `Math` classes are `final`, so nobody can make a subclass of them.

> [!WARNING]
> **Try it:** make `getName()` final in `Shape`, then try overriding it in `Square`.

## Review Quiz

[Overriding and super Quiz](quiz/review.csv)

## Practice

Write your code in each editor and click **Test Run** until every test passes. (Or `ccm get` it and work in Labs.)

### 1. Animal Noises

[Animal Noises](exercises/e02-animal-noises/prompt.md)

### 2. Manager Pay

[Manager Pay](exercises/e03-manager-pay/prompt.md)

## Homework

### Checking and Savings

[Checking and Savings](exercises/e04-checking-and-savings/prompt.md)

## Readings

### Further

- Head First Java (Sierra, Bates & Gee), Chapter 7: "Which method is called?" (p. 177), the rules for overriding and overloading (pp. 192 to 193)
- Head First Java (Sierra, Bates & Gee), Chapter 9: superclass constructors (pp. 253 to 257)
- Introduction to Java Programming (Liang), 11.3: Using the super Keyword
- Introduction to Java Programming (Liang), 11.4: Overriding Methods
- Introduction to Java Programming (Liang), 11.5: Overriding vs. Overloading
- Introduction to Java Programming (Liang), 11.14 and 11.15: protected, and Preventing Extending and Overriding
