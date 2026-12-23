---
title: "School Directory"
type: homework
difficulty: hard
---

A school directory keeps track of people. Some are students, some are employees, and some employees are faculty (teachers). `main` is already written, and `Person` is started. Build the rest of the tree:

```
         Person
        /      \
   Student    Employee
                 |
              Faculty
```

**`Person`** already has a name, an email, a constructor and getters. Add:

- `toString()`, which gives back the name, a space, and the email inside `< >`: `Ana Lopez <ana@example.com>`
- `equals`. Two people are equal if they have the same **email**, even if their names are written differently

**`Student`** extends `Person`:

- Four **constants** (`public static final String`): `FRESHMAN`, `SOPHOMORE`, `JUNIOR` and `SENIOR`, set to `"freshman"`, `"sophomore"`, `"junior"` and `"senior"`
- A **private** `String status`, with `getStatus()` and `setStatus(String status)`
- A constructor that takes a name, an email and a status
- `toString()`: start with `Person`'s text, then add a comma, a space and the status

**`Employee`** extends `Person`:

- A **private** `int office` (the office number), with `getOffice()`
- A constructor that takes a name, an email and an office
- `toString()`: start with `Person`'s text, then add `, office ` and the number

**`Faculty`** extends `Employee`:

- A **private** `String rank` (like `"Professor"`), with `getRank()`
- A constructor that takes a name, an email, an office and a rank
- `toString()`: start with `Employee`'s text, then add a comma, a space and the rank

When it works, the program prints:

```
Person: Ana Lopez <ana@example.com>
Student: Ben Ortiz <ben@example.com>, sophomore
Employee: Cy Park <cy@example.com>, office 204
Faculty: Dee Shah <dee@example.com>, office 118, Professor
Student: Ben Ortiz <ben@example.com>, junior
true
false
false
[Ben Ortiz <ben@example.com>, junior, Eli Grant <eli@example.com>, freshman]
true
```

**Hints:**
- Each subclass's `toString()` should use `super.toString()`. Then `Faculty` gets the name, email and office without writing any of that code.
- `Student`, `Employee` and `Faculty` don't need their own `equals`. They inherit `Person`'s, which is why the last line is `true`.
- `Faculty`'s constructor calls `Employee`'s constructor with `super(...)`, and `Employee`'s calls `Person`'s.

*Adapted from Programming Exercise 11.2 in Introduction to Java Programming (Liang).*

## In Labs

Download it, write your code in `Main.java`, and check it:

```bash
ccm get school-directory
cd school-directory
ccm test
```

When it works, copy **all** of `Main.java` into the assignment on Charging Courses and hand it in.
