public class Square extends Shape {
    // --- Constructors and super ---
    public Square() {
        super("square", 50, 50);
    }

    // --- protected and final ---
    // Won't compile: getName() in Shape is final.
    // @Override
    // public String getName() {
    //     return "SQUARE";
    // }
}
