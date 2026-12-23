---
title: "Matching Cards"
type: practice
difficulty: medium
---

`Card` has a rank, a suit and a `toString()` method. Run `main` as written. Two separate Ace of Spades cards compare as unequal, so `hand.contains(...)` can't find a matching card by rank and suit.

Override `equals` in `Card`. Two cards are equal if they have the same rank **and** the same suit.

```
Ace of Spades == Ace of Spades: false
Ace of Spades equals Ace of Spades: true
Ace of Spades equals Ace of Hearts: false
Ace of Spades equals King of Spades: false
Ace of Spades equals "Ace of Spades": false
Hand: [Seven of Clubs, Queen of Hearts, Ace of Spades]
Has the Queen of Hearts? true
Has the Queen of Spades? false
The Ace of Spades is at index 2
Hand: [Queen of Hearts, Ace of Spades]
```

**Hints:**
- The parameter has to be `Object o`, not `Card`. Use `@Override` and the compiler will tell you if you get it wrong.
- Start with `if (o instanceof Card other)`, like `Robot`'s `equals` in the lesson.
- `rank` and `suit` are Strings, so compare them with `.equals()`.
- Notice the first line is still `false`. You didn't change what `==` does.

## In Labs

Prefer to work in Charging Courses Labs? Download it, write your code in `Main.java`, and check it:

```bash
ccm get matching-cards
cd matching-cards
ccm test
```
