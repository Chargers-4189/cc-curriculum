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
    @Override
    public String toString() {
        return name + " <" + email + ">";
    }

    @Override
    public boolean equals(Object o) {
        if (o instanceof Person other) {
            return email.equals(other.email);
        }
        return false;
    }
}

class Student extends Person {
    // Write the Student class here.
    public static final String FRESHMAN = "freshman";
    public static final String SOPHOMORE = "sophomore";
    public static final String JUNIOR = "junior";
    public static final String SENIOR = "senior";

    private String status;

    public Student(String name, String email, String status) {
        super(name, email);
        this.status = status;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }

    @Override
    public String toString() {
        return super.toString() + ", " + status;
    }
}

class Employee extends Person {
    // Write the Employee class here.
    private int office;

    public Employee(String name, String email, int office) {
        super(name, email);
        this.office = office;
    }

    public int getOffice() {
        return office;
    }

    @Override
    public String toString() {
        return super.toString() + ", office " + office;
    }
}

class Faculty extends Employee {
    // Write the Faculty class here.
    private String rank;

    public Faculty(String name, String email, int office, String rank) {
        super(name, email, office);
        this.rank = rank;
    }

    public String getRank() {
        return rank;
    }

    @Override
    public String toString() {
        return super.toString() + ", " + rank;
    }
}
