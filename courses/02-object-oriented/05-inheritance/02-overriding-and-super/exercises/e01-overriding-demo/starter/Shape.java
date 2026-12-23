public class Shape {
    private String name;
    private double width;
    private double height;

    // --- Constructors and super ---

    public void setName(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }

    public void setSize(double width, double height) {
        this.width = width;
        this.height = height;
    }

    // --- Overriding vs Overloading ---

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
}
