// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("Runs main")
    void case1() {
        TestUtil.assertOutput(Main.class, "", "Person: Ana Lopez <ana@example.com>\nStudent: Ben Ortiz <ben@example.com>, sophomore\nEmployee: Cy Park <cy@example.com>, office 204\nFaculty: Dee Shah <dee@example.com>, office 118, Professor\nStudent: Ben Ortiz <ben@example.com>, junior\ntrue\nfalse\nfalse\n[Ben Ortiz <ben@example.com>, junior, Eli Grant <eli@example.com>, freshman]\ntrue");
    }
}
