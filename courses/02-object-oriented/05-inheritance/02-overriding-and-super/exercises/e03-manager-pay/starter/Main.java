public class Main {
    public static void main(String[] args) {
        Employee quinn = new Employee("Quinn", 52000);
        Manager caleb = new Manager("Caleb", 60000, 8000);

        System.out.println(quinn.describe());
        System.out.println(caleb.describe());

        System.out.println(quinn.getName() + " earns $" + quinn.getPay());
        System.out.println(caleb.getName() + " earns $" + caleb.getPay());

        caleb.raise(5000);   // raise() comes from Employee
        caleb.setBonus(10000);
        System.out.println(caleb.getName() + " now earns $" + caleb.getPay());
    }
}

// Employee is done.
class Employee {
    private String name;
    private int salary;

    public Employee(String name, int salary) {
        this.name = name;
        this.salary = salary;
    }

    public String getName() {
        return name;
    }

    public int getPay() {
        return salary;
    }

    public void raise(int amount) {
        salary += amount;
    }

    public String describe() {
        return name + ", employee";
    }
}

class Manager extends Employee {
    // Write the Manager class here.

}
