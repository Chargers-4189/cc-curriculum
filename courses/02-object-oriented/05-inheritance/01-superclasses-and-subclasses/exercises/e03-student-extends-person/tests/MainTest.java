// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("Runs main")
    void case1() {
        TestUtil.assertOutput(Main.class, "", "Ana is 15\nAna is in grade 10\nAna has 11 credits\nAna is 16 and in grade 11\nCoach Lee is 41");
    }
}
