// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("Runs main")
    void case1() {
        TestUtil.assertOutput(Main.class, "", "Ace of Spades == Ace of Spades: false\nAce of Spades equals Ace of Spades: true\nAce of Spades equals Ace of Hearts: false\nAce of Spades equals King of Spades: false\nAce of Spades equals \"Ace of Spades\": false\nHand: [Seven of Clubs, Queen of Hearts, Ace of Spades]\nHas the Queen of Hearts? true\nHas the Queen of Spades? false\nThe Ace of Spades is at index 2\nHand: [Queen of Hearts, Ace of Spades]");
    }
}
