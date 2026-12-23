public class ShapeTester {
    public static void main(String[] args) {
        // --- Duplicate Code ---
        Square square = new Square();
        Circle circle = new Circle();
        Triangle triangle = new Triangle();

        System.out.println("--- user clicked the square ---");
        square.rotate();
        square.playSound();
        System.out.println();

        System.out.println("--- user clicked the circle ---");
        circle.rotate();
        circle.playSound();
        System.out.println();

        System.out.println("--- user clicked the triangle ---");
        triangle.rotate();
        triangle.playSound();
        System.out.println();

        // --- Superclasses and Subclasses ---

        // --- What Gets Inherited ---

        // --- Adding to a Subclass ---

        // --- Inheritance Trees ---

        // --- IS-A and HAS-A ---
        // Which of these pass the IS-A test? Write IS-A, HAS-A, or neither next to each.
        // Circle and Shape:
        // Robot and Drivetrain:
        // Shooter and Subsystem:
        // Tub and Bathroom:
        // Square and Circle:
    }
}
