import java.util.ArrayList;

public class Main {
    public static void main(String[] args) {
        Card a = new Card("Ace", "Spades");
        Card b = new Card("Ace", "Spades");
        Card c = new Card("Ace", "Hearts");
        Card d = new Card("King", "Spades");

        System.out.println(a + " == " + b + ": " + (a == b));
        System.out.println(a + " equals " + b + ": " + a.equals(b));
        System.out.println(a + " equals " + c + ": " + a.equals(c));
        System.out.println(a + " equals " + d + ": " + a.equals(d));
        System.out.println(a + " equals \"Ace of Spades\": " + a.equals("Ace of Spades"));

        ArrayList<Card> hand = new ArrayList<>();
        hand.add(new Card("Seven", "Clubs"));
        hand.add(new Card("Queen", "Hearts"));
        hand.add(new Card("Ace", "Spades"));
        System.out.println("Hand: " + hand);
        System.out.println("Has the Queen of Hearts? " + hand.contains(new Card("Queen", "Hearts")));
        System.out.println("Has the Queen of Spades? " + hand.contains(new Card("Queen", "Spades")));
        System.out.println("The Ace of Spades is at index " + hand.indexOf(a));

        hand.remove(new Card("Seven", "Clubs"));
        System.out.println("Hand: " + hand);
    }
}

class Card {
    private String rank;
    private String suit;

    public Card(String rank, String suit) {
        this.rank = rank;
        this.suit = suit;
    }

    @Override
    public String toString() {
        return rank + " of " + suit;
    }

    // Write equals here.
    @Override
    public boolean equals(Object o) {
        if (o instanceof Card other) {
            return rank.equals(other.rank) && suit.equals(other.suit);
        }
        return false;
    }
}
