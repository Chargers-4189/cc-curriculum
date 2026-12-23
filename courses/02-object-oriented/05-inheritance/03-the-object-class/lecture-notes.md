## Every Class Extends Object

- Ask where getClass() came from. Robot doesn't have it
- Draw Object at the top of the Shape tree
- End of the constructor chain from Overriding and super

## toString

- Print a robot first. `Robot@7ad041f3`: class name, `@`, hash code in hex. The number may differ on another run
- Liang calls it a memory address. Use the Java docs' term, hash code
- println and + call toString() for you
- ArrayList's toString calls each item's toString
- Have them write it, then print the robot and the list again

## == and equals (spend time here)

- Revisit the string comparison rule from Relational and Logical Operators
- Draw a and b as two remotes pointing at two String objects with the same letters
- == compares the remotes, equals compares what's inside (if the class says how)
- Identical string literals share an object. Ask why `==` can seem to work when testing with literals

## Writing equals

- Show the two `Robot` objects on the map. Trace each reference. Ask what `==` and the inherited `equals()` return, then predict what changes after the override
- Object's equals is this == obj. Show it
- Walk through the four lines of Robot's equals
- Preview the `instanceof` pattern. Explain it in Casting and instanceof (Polymorphism chapter). It needs Java 16+; `ccm` needs 17+
- other.name works: private is per class, not per object
- Have them write equals(Robot other) with @Override and read the error. Same overriding vs overloading lesson as before
- If asked: override `hashCode()` along with `equals()`. Save the details for hash-based collections such as `HashMap` and `HashSet`

## Why equals Matters

- contains, indexOf, remove(Object) all call equals
- Run them before and after writing equals
