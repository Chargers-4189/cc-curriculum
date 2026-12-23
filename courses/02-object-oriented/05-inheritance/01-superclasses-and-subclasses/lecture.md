> **Objectives**
> - Explain what inheritance is and why we use it
> - Write a subclass with `extends`
> - Tell what a subclass inherits, and what it can't use directly
> - Add new variables and methods to a subclass
> - Use the IS-A test to check an inheritance design, and tell IS-A from HAS-A
>
> **Prerequisites:** [Shape Wars](../../01-introduction-to-oop/02-shape-wars/lecture.md) and [Encapsulation](../../03-building-classes/03-encapsulation/lecture.md)

*Parts of this lesson are adapted from Head First Java (Sierra, Bates & Gee), Chapter 7, and Introduction to Java Programming (Liang), 11.1 and 11.2.*

*Memory diagrams made with the [CS1302 Code Visualizer](https://github.com/cs1302uga/cs1302-code-visualizer) (Livengood & Cotterell).*

## Follow Along

In Charging Courses Labs, run `ccm get inheritance-demo`. Work in `Shape.java` and the other shape classes. Write each section's code under its matching `// --- Section ---` comment, and run `ShapeTester` as you go.

## Duplicate Code

Remember Shape Wars? Team B won with a class for each shape, but Team A had one good point. Open `Square.java`, `Circle.java` and `Triangle.java`. What's the same in all three?

```java
public class Square {
    double width = 50;
    double height = 50;

    void rotate() {
        System.out.println("Rotating the square 360 degrees around ("
                + width / 2 + ", " + height / 2 + ")");
    }

    void playSound() {
        System.out.println("Playing square.wav");
    }
}
```

All three classes have `width`, `height`, `rotate()` and `playSound()`. The numbers and names change, but the code works the same way. To change how all shapes rotate, we'd have to edit three methods.

We got rid of repeated code inside a program with methods. To get rid of repeated code across **classes**, we use **inheritance**.

## Superclasses and Subclasses

Look at what the shapes have in common, and pull it out into a new class called `Shape`:

```java
public class Shape {
    private String name;
    private double width;
    private double height;

    public void setName(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }

    public void setSize(double width, double height) {
        this.width = width;
        this.height = height;
    }

    public double getWidth() {
        return width;
    }

    public double getHeight() {
        return height;
    }

    public void rotate() {
        System.out.println("Rotating the " + name + " 360 degrees around ("
                + width / 2 + ", " + height / 2 + ")");
    }

    public void playSound() {
        System.out.println("Playing " + name + ".wav");
    }
}
```

Then tell each shape that it's a kind of `Shape`, using **`extends`**:

```java
public class Square extends Shape {
    public Square() {
        setName("square");
        setSize(50, 50);
    }
}
```

That's the whole `Square` class. Do the same for `Circle` (40 by 40) and `Triangle` (60 by 30), then run `ShapeTester`. What prints?

The exact same output as before. `square.rotate()` still works, even though `Square` doesn't have a `rotate()` method anymore. It **inherits** it from `Shape`.

- `Shape` is the **superclass** (also called the parent class)
- `Square`, `Circle` and `Triangle` are **subclasses** (child classes)
- A subclass **extends** its superclass and **inherits** members it can use, like the public methods in `Shape`

![Class tree with arrows from Square, Circle and Triangle up to Shape](assets/diagram-shape-class-tree.png)

Read each arrow as “extends.” This tree shows how the **classes** are related. We'll use a memory map to count objects.

Now `rotate()` is written once. Change it in `Shape` and every shape changes with it.

In `Square`'s constructor, `setName` and `setSize` are called without a dot. `Square` can call those inherited methods the same way it calls its own.

## What Gets Inherited

What if `Circle` uses `width` directly?

```java
public double getRadius() {
    return width / 2;
}
```

```
error: width has private access in Shape
```

But `Circle` extends `Shape`. Why can't it use `width`?

- **public** members are inherited, and the subclass can use them like its own
- **private** members can't be used outside their own class, **not even by a subclass**

Picture `Circle circle = new Circle();`. How many shape objects does that line make? Where do the fields from `Shape` go?

![The circle reference points to one Circle object with name circle, width 40.0 and height 40.0](assets/map-circle-fields.png)

Follow the arrow from `circle` in `main` to the object on the right. There's one `Circle` object, with `name`, `width` and `height` inside it. `Shape` declares those fields, and only code in `Shape` can access them directly. In `Circle`, use the public getters and setters that `Shape` provides.

The number in a label like `Circle@72` helps you tell which object an arrow points to. It isn't a memory address.

```java
public double getRadius() {
    return getWidth() / 2;
}
```

> [!WARNING]
> **Try it:** write `return width / 2;` in `Circle`, read the error, then change it to `getWidth()`.

Constructors aren't inherited either. `Square` gets `Shape`'s methods, but you can't say `new Square("square", 50, 50)` unless `Square` has a constructor like that. We'll see how subclass constructors work with their superclass in [Overriding and super](../02-overriding-and-super/lecture.md#constructors-and-super).

## Adding to a Subclass

A subclass can also add its **own** instance variables and methods. Only circles have a radius, so `getRadius()` goes in `Circle`, not in `Shape`:

```java
public class Circle extends Shape {
    public Circle() {
        setName("circle");
        setSize(40, 40);
    }

    public double getRadius() {
        return getWidth() / 2;
    }
}
```

```java
System.out.println("The circle's radius is " + circle.getRadius());   // 20.0
square.getRadius();   // won't compile
```

A circle can do everything a shape can do, plus more. A square can't use `getRadius()`, because it isn't a circle.

Here, `Circle` can do more than `Shape`: it has the inherited methods and adds `getRadius()`. Inheritance goes from superclass to subclass, so adding `getRadius()` to `Circle` doesn't add it to `Shape`.

## Inheritance Trees

A subclass can have its own subclasses. Head First Java designs an animal simulation this way. Every animal eats, sleeps, roams and makes noise, so those go in `Animal`. Wolves and dogs both roam in packs, so they get a `Canine` class in the middle:

```
           Animal
     makeNoise() eat()
     sleep() roam()
         /       \
    Feline       Canine
    roam()       roam()
    /   \        /   \
  Cat  Lion    Dog  Wolf
```

A `Wolf` extends `Canine`, and `Canine` extends `Animal`, so a wolf inherits from both. It can `sleep()` even though neither `Wolf` nor `Canine` has a `sleep()` method.

When you design a tree:

1. Look for classes that have the same variables and methods
2. Put what they have in common in a superclass
3. Look for smaller groups that share even more, and give them their own class in the middle

A class can extend at most **one** class directly. That's called **single inheritance**. You can't write `class Wolf extends Canine, Pet`. A superclass can have many subclasses, like the three that extend `Shape`.

## IS-A and HAS-A

How do you know if one class should extend another? Use the **IS-A test**. Say it out loud: "a ___ is a ___."

- A circle is a shape. Yes, `Circle extends Shape` works
- A wolf is a canine. Yes
- A surgeon is a doctor. Yes

The test works all the way up the tree: a wolf is a canine, and a wolf is an animal too.

Try it with a bathroom and a tub. Is a tub a bathroom? Is a bathroom a tub? Neither passes.

A bathroom **has a** tub. That's a **HAS-A** relationship. In code, give `Bathroom` an instance variable that refers to a `Tub`:

```java
public class Bathroom {
    private Tub tub;
    private Sink sink;
}
```

You already know HAS-A. A `Robot` with a `String name` has a name. A team with an `ArrayList<Robot>` has robots.

IS-A only goes one way. A triangle is a shape, but a shape isn't always a triangle. So `Triangle extends Shape` is right, and `Shape extends Triangle` is wrong.

Use the IS-A test even when you want to reuse code. `Potato extends Animal` could give `Potato` a `print()` method. Ask the same question: is a potato an animal?

> [!INFO]
> You'll see both in robot code. In WPILib's command-based framework, `public class Intake extends SubsystemBase` says an intake **is a** subsystem. A robot **has** an intake, a drivetrain and a shooter. `RobotContainer` can keep those subsystems as instance variables.

> [!WARNING]
> **Try it:** label each pair at the bottom of `ShapeTester` as IS-A, HAS-A or neither.

## Review Quiz

[Superclasses and Subclasses Quiz](quiz/review.csv)

## Practice

Write your code in each editor and click **Test Run** until every test passes. (Or `ccm get` it and work in Labs.)

### 1. Mechanism Superclass

[Mechanism Superclass](exercises/e02-mechanism-superclass/prompt.md)

### 2. Student Extends Person

[Student Extends Person](exercises/e03-student-extends-person/prompt.md)

## Homework

### Triangle Class

[Triangle Class](exercises/e04-triangle-class/prompt.md)

## Readings

### Further

- Head First Java (Sierra, Bates & Gee), Chapter 7: Better Living in Objectville (pp. 168 to 183)
- Introduction to Java Programming (Liang), 11.1: Introduction
- Introduction to Java Programming (Liang), 11.2: Superclasses and Subclasses
