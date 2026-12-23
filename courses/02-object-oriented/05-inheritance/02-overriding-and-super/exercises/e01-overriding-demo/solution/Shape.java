public class Shape {
    private String name;
    private double width;
    private double height;

    // --- Constructors and super ---
    // Every shape needs a name and a size, so the constructor asks for them.
    public Shape(String name, double width, double height) {
        this.name = name;
        this.width = width;
        this.height = height;
    }

    // --- protected and final ---
    // final: no subclass can override getName().
    public final String getName() {
        return name;
    }

    public void setSize(double width, double height) {
        this.width = width;
        this.height = height;
    }

    // --- Overriding vs Overloading ---
    // Same name as the setSize above, different parameters. That's overloading.
    public void setSize(double side) {
        setSize(side, side);
    }

    public double getWidth() {
        return width;
    }

    public double getHeight() {
        return height;
    }

    public void rotate() {
        System.out.println("Rotating the " + name + " 360 degrees around ("
                + width / 2 + ", " + height / 2 + ")");
    }

    public void playSound() {
        System.out.println("Playing " + name + ".wav");
    }

    // --- Calling the Superclass Version ---
    public String describe() {
        return name + " (" + width + " x " + height + ")";
    }
}
