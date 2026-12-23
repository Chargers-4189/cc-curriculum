---
title: "Animal Noises"
type: practice
difficulty: easy
---

`Animal` is already written. Its constructor takes a name, and it has `getName()`, `makeNoise()` and `sleep()`. `main` is done too. Write three subclasses of `Animal`:

- `Dog`: makes the noise `Woof`
- `Cat`: makes the noise `Meow`, and sleeps in a sunny spot
- `Cow`: makes the noise `Moo`

Give each class a constructor that passes the name to `Animal`. Use `@Override` on every method you change. Keep the inherited version when the behavior is the same.

```
Something makes a noise
Rex says Woof
Tom says Meow
Bess says Moo
Rex is sleeping
Tom is sleeping in a sunny spot
```

**Hints:**
- `name` is private in `Animal`. Use `getName()`.
- If you get `constructor Animal in class Animal cannot be applied to given types`, your constructor needs `super(name);` as its first line.

## In Labs

Prefer to work in Charging Courses Labs? Download it, write your code in `Main.java`, and check it:

```bash
ccm get animal-noises
cd animal-noises
ccm test
```
