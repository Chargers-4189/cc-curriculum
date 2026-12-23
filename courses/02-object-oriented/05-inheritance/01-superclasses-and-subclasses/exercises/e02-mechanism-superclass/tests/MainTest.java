// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("Runs main")
    void case1() {
        TestUtil.assertOutput(Main.class, "", "Intake: off\nShooter: off\nIntake is off\nIntake picked up a game piece\nShooter fired at 4000 RPM\nShooter is off\nIntake: on\nShooter: off");
    }
}
