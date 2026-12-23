// --- Overriding a Method ---
public class Amoeba extends Shape {
    // The amoeba rotates around a point at one end, not its center.
    private double xPoint = 0;
    private double yPoint = 10;

    // --- Constructors and super ---
    public Amoeba() {
        super("amoeba", 35, 20);
    }

    // --- Overriding a Method ---
    // --- @Override ---
    @Override
    public void rotate() {
        System.out.println("Rotating the amoeba 360 degrees around ("
                + xPoint + ", " + yPoint + ")");
    }

    @Override
    public void playSound() {
        System.out.println("Playing amoeba.mp3");
    }

    // --- Rules for Overriding ---
    // Won't compile: can't make an inherited public method private.
    // @Override
    // private void playSound() { ... }
}
