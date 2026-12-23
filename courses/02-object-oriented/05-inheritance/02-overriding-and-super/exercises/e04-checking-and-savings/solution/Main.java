public class Main {
    public static void main(String[] args) {
        SavingsAccount savings = new SavingsAccount(1001, 500);
        CheckingAccount checking = new CheckingAccount(1002, 200, 100);

        System.out.println(savings.describe());
        System.out.println(checking.describe());

        System.out.println("--- Savings ---");
        savings.withdraw(150);
        savings.withdraw(400);   // more than the balance
        savings.deposit(50);
        System.out.println(savings.describe());

        System.out.println("--- Checking ---");
        checking.withdraw(250);  // goes below $0, but inside the limit
        System.out.println(checking.describe());
        checking.withdraw(100);  // past the limit
        checking.withdraw(50);   // exactly to the limit
        System.out.println(checking.describe());
        checking.deposit(300);
        System.out.println(checking.describe());
    }
}

// Account is done.
class Account {
    private int id;
    private double balance;

    public Account(int id, double balance) {
        this.id = id;
        this.balance = balance;
    }

    public int getId() {
        return id;
    }

    public double getBalance() {
        return balance;
    }

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    // A plain Account doesn't check anything. Each kind of account decides its own rules.
    public void withdraw(double amount) {
        balance -= amount;
    }

    public String describe() {
        return "Account #" + id + ": $" + String.format("%.2f", balance);
    }
}

class SavingsAccount extends Account {
    // Write the SavingsAccount class here.
    public SavingsAccount(int id, double balance) {
        super(id, balance);
    }

    @Override
    public void withdraw(double amount) {
        if (amount > getBalance()) {
            System.out.println("Declined: savings can't go below $0");
        } else {
            super.withdraw(amount);
        }
    }

    @Override
    public String describe() {
        return "Savings " + super.describe();
    }
}

class CheckingAccount extends Account {
    // Write the CheckingAccount class here.
    private double overdraftLimit;

    public CheckingAccount(int id, double balance, double overdraftLimit) {
        super(id, balance);
        this.overdraftLimit = overdraftLimit;
    }

    @Override
    public void withdraw(double amount) {
        if (amount > getBalance() + overdraftLimit) {
            System.out.println("Declined: over the overdraft limit");
        } else {
            super.withdraw(amount);
        }
    }

    @Override
    public String describe() {
        return "Checking " + super.describe() + " (can go $"
                + String.format("%.2f", overdraftLimit) + " below $0)";
    }
}
