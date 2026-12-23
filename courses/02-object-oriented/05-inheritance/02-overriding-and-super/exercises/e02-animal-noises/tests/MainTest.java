// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("Runs main")
    void case1() {
        TestUtil.assertOutput(Main.class, "", "Something makes a noise\nRex says Woof\nTom says Meow\nBess says Moo\nRex is sleeping\nTom is sleeping in a sunny spot");
    }
}
