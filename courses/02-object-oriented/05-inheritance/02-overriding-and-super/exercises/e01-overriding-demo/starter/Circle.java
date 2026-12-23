public class Circle extends Shape {
    // --- Constructors and super ---
    public Circle() {
        setName("circle");
        setSize(40, 40);
    }

    public double getRadius() {
        return getWidth() / 2;
    }

    // --- Calling the Superclass Version ---
}
