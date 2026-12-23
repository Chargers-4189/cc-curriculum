## Overriding a Method

- Spec Change 2 from Shape Wars, now with inheritance
- Amoeba extends Shape and writes its own rotate() and playSound()
- Square has no rotate(), so it uses Shape's. "The lowest one wins": draw the Wolf / Canine / Animal tree and trace three calls
- Ask which existing shape classes we had to edit to add `Amoeba`

## @Override

- Live-code the playsound typo first, without @Override. It runs and plays amoeba.wav. Ask why
- Then add @Override and read the error
- Use `@Override` on every override

## Calling the Superclass Version

- describe() in Shape, then Circle adds the radius with super.describe()
- Ask what happens without `super.`. Run it once to show `StackOverflowError`
- No super.super

## Rules for Overriding

- Same parameters, same return type or a subtype, at least as accessible
- Try private playSound() and read the error
- Private and static methods can't be overridden

## Overriding vs Overloading

- They've seen overloading in Constructors
- Table on the board
- Liang's `p(int)` / `p(double)` example: predict both lines, then run it and trace which overload each call uses

## Constructors and super (spend time here)

- Add the Shape constructor live and let every subclass break. Read the error together: "required: String,double,double, found: no arguments"
- The compiler supplied `super()` in each subclass constructor. `Shape` no longer has a no-arg constructor
- Fix with `super("square", 50, 50)`. `name` is private in `Shape`
- Constructors aren't inherited
- Trace the steps in “Making one Square.” Ask which constructor starts first and which finishes first
- Compare the two `Square` maps. Both `this` arrows have the same target. Ask when `square` gets its reference in `main`
- Hippo example: predict the order. Draw the stack: Hippo() pushed first, Animal() finishes first
- Teach `super(...)` first for Java 17 (`ccm`'s minimum and WPILib 2026's Java version). If asked about Java 25, flexible constructor bodies allow some statements before `super(...)`

## protected and final

- protected: class, subclasses, same package. Still keep fields private and use getters
- final method / final class. Pays off the Static and Final promise
- String and Math are final
