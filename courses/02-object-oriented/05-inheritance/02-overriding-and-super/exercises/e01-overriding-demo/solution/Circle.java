public class Circle extends Shape {
    // --- Constructors and super ---
    public Circle() {
        super("circle", 40, 40);
    }

    public double getRadius() {
        return getWidth() / 2;
    }

    // --- Calling the Superclass Version ---
    // Do everything Shape's describe() does, then add the radius.
    @Override
    public String describe() {
        return super.describe() + ", radius " + getRadius();
    }
}
