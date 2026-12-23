// Generated from cases.csv by tools/cases.py. Edit cases.csv, not this file.
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class MainTest {
    @Test
    @DisplayName("3, 4, 5 red")
    void case1() {
        TestUtil.assertOutput(Main.class, "3 4 5\nred\ntrue\n", "Enter three sides: Enter a color: Filled? (true or false): Sides: 3.0, 4.0, 5.0\nArea: 6.00\nPerimeter: 12.00\nColor: red\nFilled: true\nA default triangle is white with area 0.43");
    }

    @Test
    @DisplayName("6, 6, 6 blue")
    void case2() {
        TestUtil.assertOutput(Main.class, "6 6 6\nblue\nfalse\n", "Enter three sides: Enter a color: Filled? (true or false): Sides: 6.0, 6.0, 6.0\nArea: 15.59\nPerimeter: 18.00\nColor: blue\nFilled: false\nA default triangle is white with area 0.43");
    }

    @Test
    @DisplayName("5, 5, 8 green")
    void case3() {
        TestUtil.assertOutput(Main.class, "5 5 8\ngreen\ntrue\n", "Enter three sides: Enter a color: Filled? (true or false): Sides: 5.0, 5.0, 8.0\nArea: 12.00\nPerimeter: 18.00\nColor: green\nFilled: true\nA default triangle is white with area 0.43");
    }

    @Test
    @DisplayName("2.5, 3.5, 4 yellow")
    void case4() {
        TestUtil.assertOutput(Main.class, "2.5 3.5 4\nyellow\nfalse\n", "Enter three sides: Enter a color: Filled? (true or false): Sides: 2.5, 3.5, 4.0\nArea: 4.33\nPerimeter: 10.00\nColor: yellow\nFilled: false\nA default triangle is white with area 0.43");
    }
}
