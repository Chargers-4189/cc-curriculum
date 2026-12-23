// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("Runs main")
    void case1() {
        TestUtil.assertOutput(Main.class, "", "Quinn, employee\nCaleb, employee and manager\nQuinn earns $52000\nCaleb earns $68000\nCaleb now earns $75000");
    }
}
