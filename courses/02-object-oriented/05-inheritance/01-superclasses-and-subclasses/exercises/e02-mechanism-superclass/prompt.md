---
title: "Mechanism Superclass"
type: practice
difficulty: easy
---

`Intake` and `Shooter` both extend `Mechanism`. They use the same methods to set a name and check whether they're enabled. `main` is already written. Write the `Mechanism` superclass:

- A **private** `String name` and a **private** `boolean enabled` (a mechanism starts off)
- `setName(String name)` and `getName()`
- `enable()` and `disable()`, which turn it on and off
- `isEnabled()`, which returns whether the mechanism is on
- `printStatus()`, which prints the name, a colon, and `on` or `off`

```
Intake: off
Shooter: off
Intake is off
Intake picked up a game piece
Shooter fired at 4000 RPM
Shooter is off
Intake: on
Shooter: off
```

**Hint:** Read `Intake` and `Shooter` first. Every method they call that they don't define has to be in `Mechanism`.

## In Labs

Prefer to work in Charging Courses Labs? Download it, write your code in `Main.java`, and check it:

```bash
ccm get mechanism-superclass
cd mechanism-superclass
ccm test
```
