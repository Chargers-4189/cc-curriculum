// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("Runs main")
    void case1() {
        TestUtil.assertOutput(Main.class, "", "(0, 0)\nDrive to (3, 4)\nThe goal moved to (2, 6)\nPath: [(0, 0), (1, 3), (2, 6)]");
    }
}
