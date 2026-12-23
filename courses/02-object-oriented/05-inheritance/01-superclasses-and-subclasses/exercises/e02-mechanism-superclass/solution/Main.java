public class Main {
    public static void main(String[] args) {
        Intake intake = new Intake();
        Shooter shooter = new Shooter();

        intake.printStatus();
        shooter.printStatus();

        intake.pickUp();
        intake.enable();
        intake.pickUp();

        shooter.enable();
        shooter.setRpm(4000);
        shooter.shoot();
        shooter.disable();
        shooter.shoot();

        intake.printStatus();
        shooter.printStatus();
    }
}

// Intake and Shooter are done. They use methods they inherit from Mechanism.
class Intake extends Mechanism {
    public Intake() {
        setName("Intake");
    }

    public void pickUp() {
        if (isEnabled()) {
            System.out.println("Intake picked up a game piece");
        } else {
            System.out.println("Intake is off");
        }
    }
}

class Shooter extends Mechanism {
    private int rpm;

    public Shooter() {
        setName("Shooter");
    }

    public void setRpm(int rpm) {
        this.rpm = rpm;
    }

    public void shoot() {
        if (isEnabled()) {
            System.out.println("Shooter fired at " + rpm + " RPM");
        } else {
            System.out.println("Shooter is off");
        }
    }
}

class Mechanism {
    // Write the Mechanism class here.
    private String name;
    private boolean enabled;

    public void setName(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }

    public void enable() {
        enabled = true;
    }

    public void disable() {
        enabled = false;
    }

    public boolean isEnabled() {
        return enabled;
    }

    public void printStatus() {
        if (enabled) {
            System.out.println(name + ": on");
        } else {
            System.out.println(name + ": off");
        }
    }
}
