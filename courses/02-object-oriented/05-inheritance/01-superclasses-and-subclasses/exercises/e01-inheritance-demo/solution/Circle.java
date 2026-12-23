// --- Superclasses and Subclasses ---
public class Circle extends Shape {
    public Circle() {
        setName("circle");
        setSize(40, 40);
    }

    // --- What Gets Inherited ---
    // width is private in Shape, so Circle can't use it directly:
    //     return width / 2;   // error: width has private access in Shape
    // It has to use the public getter it inherited.

    // --- Adding to a Subclass ---
    // Only circles have a radius, so this goes in Circle, not Shape.
    public double getRadius() {
        return getWidth() / 2;
    }
}
