// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("Runs main")
    void case1() {
        TestUtil.assertOutput(Main.class, "", "Savings Account #1001: $500.00\nChecking Account #1002: $200.00 (can go $100.00 below $0)\n--- Savings ---\nDeclined: savings can't go below $0\nSavings Account #1001: $400.00\n--- Checking ---\nChecking Account #1002: $-50.00 (can go $100.00 below $0)\nDeclined: over the overdraft limit\nChecking Account #1002: $-100.00 (can go $100.00 below $0)\nChecking Account #1002: $200.00 (can go $100.00 below $0)");
    }
}
