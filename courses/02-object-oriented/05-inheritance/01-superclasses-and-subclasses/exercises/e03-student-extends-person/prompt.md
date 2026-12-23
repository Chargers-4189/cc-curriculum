---
title: "Student Extends Person"
type: practice
difficulty: easy
---

`Person` and `main` are already written. A `Person` has a name and an age, with getters, setters and `haveBirthday()`. Write the `Student` class:

- `Student` **extends** `Person`, so every student already has a name and an age. Don't write those again
- A **private** `int grade` with `setGrade(int grade)` and `getGrade()`
- `nextGrade()`, which moves the student up one grade
- A **private** `int credits` (starts at 0), with `getCredits()`
- `addCredits(int amount)`, which adds the amount only if it's greater than 0

```
Ana is 15
Ana is in grade 10
Ana has 11 credits
Ana is 16 and in grade 11
Coach Lee is 41
```

**Hint:** `ana.setName("Ana")` and `ana.haveBirthday()` work on a `Student` because `Student` inherits them from `Person`.

*Adapted from Programming Exercise 11.2 in Introduction to Java Programming (Liang).*

## In Labs

Prefer to work in Charging Courses Labs? Download it, write your code in `Main.java`, and check it:

```bash
ccm get student-extends-person
cd student-extends-person
ccm test
```
