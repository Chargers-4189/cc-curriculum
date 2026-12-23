import java.util.ArrayList;

public class Main {
    public static void main(String[] args) {
        Person ana = new Person("Ana Lopez", "ana@example.com");
        Student ben = new Student("Ben Ortiz", "ben@example.com", Student.SOPHOMORE);
        Employee cy = new Employee("Cy Park", "cy@example.com", 204);
        Faculty dee = new Faculty("Dee Shah", "dee@example.com", 118, "Professor");

        System.out.println("Person: " + ana);
        System.out.println("Student: " + ben);
        System.out.println("Employee: " + cy);
        System.out.println("Faculty: " + dee);

        ben.setStatus(Student.JUNIOR);
        System.out.println("Student: " + ben);

        // Two people with the same email are the same person
        Person sameAna = new Person("A. Lopez", "ana@example.com");
        System.out.println(ana.equals(sameAna));
        System.out.println(ana.equals(ben));
        System.out.println(ana.equals("ana@example.com"));

        ArrayList<Student> roster = new ArrayList<>();
        roster.add(ben);
        roster.add(new Student("Eli Grant", "eli@example.com", Student.FRESHMAN));
        System.out.println(roster);
        System.out.println(roster.contains(new Student("Benjamin Ortiz", "ben@example.com", Student.JUNIOR)));
    }
}

class Person {
    private String name;
    private String email;

    public Person(String name, String email) {
        this.name = name;
        this.email = email;
    }

    public String getName() {
        return name;
    }

    public String getEmail() {
        return email;
    }

    // Write toString() and equals here.

}

class Student extends Person {
    // Write the Student class here.

}

class Employee extends Person {
    // Write the Employee class here.

}

class Faculty extends Employee {
    // Write the Faculty class here.

}
