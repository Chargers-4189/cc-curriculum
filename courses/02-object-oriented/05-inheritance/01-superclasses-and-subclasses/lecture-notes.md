## Duplicate Code

- Open Team B's Shape Wars shapes. Ask: what's written three times?
- Changing how shapes rotate means three edits. Miss one and they stop matching
- Methods fixed repeated code inside a class. Inheritance fixes it across classes

## Superclasses and Subclasses

- Build Shape together on the board: name, width, height, rotate(), playSound()
- Show the Shape Wars class tree. Read each arrow as “extends”
- Run it. Same output, rotate() written once
- Vocabulary: superclass/parent, subclass/child, extends, inherits
- `Square`'s constructor calls the inherited `setName` without a dot

## What Gets Inherited (spend time here)

- Have them try width in Circle and read the error
- Show the `circle` memory map. Ask: how many shape objects did `new Circle()` make? Which class declares the fields inside it?
- Every `Circle` has the fields from `Shape`. Only `Shape` can access its private fields directly
- Same rule as Encapsulation: go through getters and setters
- Constructors aren't inherited. Save `super()` for Overriding and super
- Some books (Head First) say "private members aren't inherited", others (Liang) say "not accessible". Both mean the subclass can't use them directly

## Adding to a Subclass

- getRadius() only makes sense for circles, so it goes in Circle
- square.getRadius() won't compile
- A subclass can add methods its superclass doesn't have (Liang 11.2)

## Inheritance Trees

- Draw Head First's Animal / Feline / Canine tree
- Wolf can sleep() because Animal can
- Single inheritance: one extends per class
- Design steps: find what's common, pull it up, look for smaller groups

## IS-A and HAS-A

- Say each pair out loud. Tub/Bathroom fails both ways: HAS-A
- Connect HAS-A to fields that hold references to other objects
- IS-A is one way. Shape extends Triangle is backwards
- Potato extends Animal to borrow print(): no
- WPILib: subsystems extend SubsystemBase (Commands v2, the 2026 framework). WPILib 2027 adds a new Commands v3 framework, so check what version the team runs before showing robot code
- Liang's Square/Rectangle note if anyone asks: a square is a rectangle in math, but extending Rectangle would give it a separate width and height it shouldn't have
