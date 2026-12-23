// --- Duplicate Code ---
public class Circle {
    double width = 40;
    double height = 40;

    void rotate() {
        System.out.println("Rotating the circle 360 degrees around ("
                + width / 2 + ", " + height / 2 + ")");
    }

    void playSound() {
        System.out.println("Playing circle.wav");
    }

    // --- Adding to a Subclass ---
}
