---
title: "Checking and Savings"
type: homework
difficulty: medium
---

`Account` and `main` are already written. An account has an ID, a balance, and `deposit` and `withdraw` methods. A plain `Account` allows withdrawals without checking the balance. Write two subclasses with their own withdrawal rules.

**`SavingsAccount`** can't go below $0:

- A constructor that takes an ID and a starting balance
- Override `withdraw(double amount)`. If the amount is more than the balance, print `Declined: savings can't go below $0` and don't take any money out. Otherwise, withdraw it like a normal account
- Override `describe()` so it puts `Savings ` in front of what `Account`'s version gives back

**`CheckingAccount`** can go below $0, but only down to its **overdraft limit**:

- A **private** `double overdraftLimit`
- A constructor that takes an ID, a starting balance and the overdraft limit
- Override `withdraw(double amount)`. If the amount is more than the balance **plus** the overdraft limit, print `Declined: over the overdraft limit` and don't take any money out. Otherwise, withdraw it like a normal account
- Override `describe()`. Start with `Checking ` and the text from `Account`'s version. End with ` (can go $100.00 below $0)`, using this account's limit in place of `100.00`. Format the limit with `String.format("%.2f", overdraftLimit)`

When it works, the program prints:

```
Savings Account #1001: $500.00
Checking Account #1002: $200.00 (can go $100.00 below $0)
--- Savings ---
Declined: savings can't go below $0
Savings Account #1001: $400.00
--- Checking ---
Checking Account #1002: $-50.00 (can go $100.00 below $0)
Declined: over the overdraft limit
Checking Account #1002: $-100.00 (can go $100.00 below $0)
Checking Account #1002: $200.00 (can go $100.00 below $0)
```

**Hints:**
- `balance` is private in `Account`. Read it with `getBalance()`, and change it with `super.withdraw(amount)`.
- Each constructor's first line is `super(...)`.
- Use `@Override` on every method you override.

*Adapted from Programming Exercise 11.3 in Introduction to Java Programming (Liang).*

## In Labs

Download it, write your code in `Main.java`, and check it:

```bash
ccm get checking-and-savings
cd checking-and-savings
ccm test
```

When it works, copy **all** of `Main.java` into the assignment on Charging Courses and hand it in.
