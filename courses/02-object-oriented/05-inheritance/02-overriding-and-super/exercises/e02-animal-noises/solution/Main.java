public class Main {
    public static void main(String[] args) {
        Animal generic = new Animal("Something");
        Dog rex = new Dog("Rex");
        Cat tom = new Cat("Tom");
        Cow bess = new Cow("Bess");

        generic.makeNoise();
        rex.makeNoise();
        tom.makeNoise();
        bess.makeNoise();

        rex.sleep();
        tom.sleep();
    }
}

// Animal is done.
class Animal {
    private String name;

    public Animal(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }

    public void makeNoise() {
        System.out.println(name + " makes a noise");
    }

    public void sleep() {
        System.out.println(name + " is sleeping");
    }
}

class Dog extends Animal {
    // Write the Dog class here.
    public Dog(String name) {
        super(name);
    }

    @Override
    public void makeNoise() {
        System.out.println(getName() + " says Woof");
    }
}

class Cat extends Animal {
    // Write the Cat class here.
    public Cat(String name) {
        super(name);
    }

    @Override
    public void makeNoise() {
        System.out.println(getName() + " says Meow");
    }

    @Override
    public void sleep() {
        System.out.println(getName() + " is sleeping in a sunny spot");
    }
}

class Cow extends Animal {
    // Write the Cow class here.
    public Cow(String name) {
        super(name);
    }

    @Override
    public void makeNoise() {
        System.out.println(getName() + " says Moo");
    }
}
