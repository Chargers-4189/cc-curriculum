public class ShapeTester {
    public static void main(String[] args) {
        Square square = new Square();
        Circle circle = new Circle();
        Triangle triangle = new Triangle();

        // --- Overriding a Method ---
        Amoeba amoeba = new Amoeba();
        square.rotate();      // Shape's version
        square.playSound();
        amoeba.rotate();      // Amoeba's version
        amoeba.playSound();

        // --- @Override ---
        // Misspell playSound in Amoeba (playsound) and @Override catches it.

        // --- Calling the Superclass Version ---
        System.out.println(square.describe());   // Shape's version
        System.out.println(circle.describe());   // Circle's version, which uses Shape's

        // --- Rules for Overriding ---
        // Same name, same parameters, same return type, and not less public.

        // --- Overriding vs Overloading ---
        triangle.setSize(10);          // the setSize(double side) version
        System.out.println(triangle.describe());
        triangle.setSize(60, 30);      // the setSize(double width, double height) version
        System.out.println(triangle.describe());

        // --- Constructors and super ---
        // Each constructor sends its name and size up to Shape with super(...).
        System.out.println(amoeba.describe());

        // --- protected and final ---
        System.out.println(square.getName());
    }
}
