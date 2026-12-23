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
        // Same output as before, but rotate() and playSound() are only written once, in Shape.

        // --- What Gets Inherited ---
        System.out.println(square.getName() + " is " + square.getWidth() + " wide");

        // --- Adding to a Subclass ---
        System.out.println("The circle's radius is " + circle.getRadius());
        // square.getRadius();   // won't compile: Square doesn't have getRadius()

        // --- Inheritance Trees ---
        // Shape is at the top. Square, Circle and Triangle are each one level down.

        // --- IS-A and HAS-A ---
        // Circle and Shape: Circle IS-A Shape
        // Robot and Drivetrain: Robot HAS-A Drivetrain
        // Shooter and Subsystem: Shooter IS-A Subsystem
        // Tub and Bathroom: Bathroom HAS-A Tub
        // Square and Circle: neither
    }
}
