import java.util.ArrayList;

public class Main {
    public static void main(String[] args) {
        Point start = new Point(0, 0);
        Point goal = new Point(3, 4);

        System.out.println(start);
        System.out.println("Drive to " + goal);

        goal.move(-1, 2);
        System.out.println("The goal moved to " + goal);

        ArrayList<Point> path = new ArrayList<>();
        path.add(start);
        path.add(new Point(1, 3));
        path.add(goal);
        System.out.println("Path: " + path);
    }
}

class Point {
    private int x;
    private int y;

    public Point(int x, int y) {
        this.x = x;
        this.y = y;
    }

    public void move(int dx, int dy) {
        x += dx;
        y += dy;
    }

    // Write toString() here.
    @Override
    public String toString() {
        return "(" + x + ", " + y + ")";
    }
}
