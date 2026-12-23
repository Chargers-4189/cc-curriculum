import java.util.ArrayList;

public class ObjectTester {
    public static void main(String[] args) {
        // --- Every Class Extends Object ---
        Robot bolt = new Robot("Bolt", 254);
        System.out.println(bolt.getClass());   // getClass() comes from Object

        // --- toString ---
        System.out.println(bolt.toString());
        System.out.println(bolt);              // same thing: println calls toString()
        System.out.println("Up next: " + bolt);

        // --- == and equals ---
        String a = "FRC";
        String b = new String("FRC");
        System.out.println(a == b);            // false: two different objects
        System.out.println(a.equals(b));       // true: same letters

        // --- Writing equals ---
        Robot bolt2 = new Robot("Bolt", 254);
        Robot volt = new Robot("Volt", 254);
        System.out.println(bolt == bolt2);       // false
        System.out.println(bolt.equals(bolt2));  // true
        System.out.println(bolt.equals(volt));   // false
        System.out.println(bolt.equals("Bolt")); // false: not a Robot

        // --- Why equals Matters ---
        ArrayList<Robot> team = new ArrayList<>();
        team.add(bolt);
        team.add(volt);
        System.out.println(team);
        System.out.println(team.contains(new Robot("Volt", 254)));   // true
        System.out.println(team.indexOf(new Robot("Volt", 254)));    // 1
        team.remove(new Robot("Bolt", 254));
        System.out.println(team);
    }
}
