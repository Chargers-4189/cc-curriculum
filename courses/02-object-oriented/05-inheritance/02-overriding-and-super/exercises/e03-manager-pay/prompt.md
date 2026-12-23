---
title: "Manager Pay"
type: practice
difficulty: medium
---

`Employee` and `main` are already written. An employee has a name and a salary, and `getPay()` returns the salary. Write `Manager`, a subclass of `Employee`:

- A manager also gets a **private** `int bonus`
- A constructor that takes a name, a salary and a bonus. Pass the name and salary to `Employee`'s constructor
- `setBonus(int bonus)`
- Override `getPay()` so a manager's pay is their salary **plus** their bonus
- Override `describe()` so it adds ` and manager` to the text from `Employee`'s version

```
Quinn, employee
Caleb, employee and manager
Quinn earns $52000
Caleb earns $68000
Caleb now earns $75000
```

**Hints:**
- `salary` is private in `Employee`, but you can get it with `super.getPay()`.
- Inside the override, `getPay()` by itself calls the same method again. Use `super.getPay()` to get the salary.

## In Labs

Prefer to work in Charging Courses Labs? Download it, write your code in `Main.java`, and check it:

```bash
ccm get manager-pay
cd manager-pay
ccm test
```
