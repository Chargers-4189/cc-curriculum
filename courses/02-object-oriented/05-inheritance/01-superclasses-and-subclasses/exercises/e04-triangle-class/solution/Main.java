import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.print("Enter three sides: ");
        double side1 = input.nextDouble();
        double side2 = input.nextDouble();
        double side3 = input.nextDouble();
        System.out.print("Enter a color: ");
        String color = input.next();
        System.out.print("Filled? (true or false): ");
        boolean filled = input.nextBoolean();

        Triangle t = new Triangle(side1, side2, side3);
        t.setColor(color);
        t.setFilled(filled);

        System.out.println("Sides: " + t.getSide1() + ", " + t.getSide2() + ", " + t.getSide3());
        System.out.printf("Area: %.2f%n", t.getArea());
        System.out.printf("Perimeter: %.2f%n", t.getPerimeter());
        System.out.println("Color: " + t.getColor());
        System.out.println("Filled: " + t.isFilled());

        Triangle plain = new Triangle();
        System.out.printf("A default triangle is %s with area %.2f%n", plain.getColor(), plain.getArea());
    }
}

// GeometricObject is done.
class GeometricObject {
    private String color = "white";
    private boolean filled;

    public String getColor() {
        return color;
    }

    public void setColor(String color) {
        this.color = color;
    }

    public boolean isFilled() {
        return filled;
    }

    public void setFilled(boolean filled) {
        this.filled = filled;
    }
}

class Triangle extends GeometricObject {
    // Write the Triangle class here.
    private double side1 = 1.0;
    private double side2 = 1.0;
    private double side3 = 1.0;

    public Triangle() {
    }

    public Triangle(double side1, double side2, double side3) {
        this.side1 = side1;
        this.side2 = side2;
        this.side3 = side3;
    }

    public double getSide1() {
        return side1;
    }

    public double getSide2() {
        return side2;
    }

    public double getSide3() {
        return side3;
    }

    public double getPerimeter() {
        return side1 + side2 + side3;
    }

    public double getArea() {
        double s = getPerimeter() / 2;
        return Math.sqrt(s * (s - side1) * (s - side2) * (s - side3));
    }
}
