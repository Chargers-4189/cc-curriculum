public class Main {
    public static void main(String[] args) {
        Student ana = new Student();
        ana.setName("Ana");
        ana.setAge(15);
        ana.setGrade(10);

        System.out.println(ana.getName() + " is " + ana.getAge());
        System.out.println(ana.getName() + " is in grade " + ana.getGrade());

        ana.addCredits(5);
        ana.addCredits(6);
        ana.addCredits(-3);   // ignored
        System.out.println(ana.getName() + " has " + ana.getCredits() + " credits");

        // A year goes by
        ana.haveBirthday();
        ana.nextGrade();
        System.out.println(ana.getName() + " is " + ana.getAge() + " and in grade " + ana.getGrade());

        Person coach = new Person();
        coach.setName("Coach Lee");
        coach.setAge(41);
        System.out.println(coach.getName() + " is " + coach.getAge());
    }
}

// Person is done.
class Person {
    private String name;
    private int age;

    public void setName(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }

    public void setAge(int age) {
        this.age = age;
    }

    public int getAge() {
        return age;
    }

    public void haveBirthday() {
        age++;
    }
}

class Student extends Person {
    // Make Student a subclass of Person, then write the parts only students have.
    private int grade;
    private int credits;

    public void setGrade(int grade) {
        this.grade = grade;
    }

    public int getGrade() {
        return grade;
    }

    public void nextGrade() {
        grade++;
    }

    public void addCredits(int amount) {
        if (amount > 0) {
            credits += amount;
        }
    }

    public int getCredits() {
        return credits;
    }
}
