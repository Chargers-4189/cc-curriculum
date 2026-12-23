public class Robot {
    private String name;
    private int teamNumber;

    public Robot(String name, int teamNumber) {
        this.name = name;
        this.teamNumber = teamNumber;
    }

    public String getName() {
        return name;
    }

    public int getTeamNumber() {
        return teamNumber;
    }

    // --- toString ---
    // Overrides Object's toString(). println calls this for us.
    @Override
    public String toString() {
        return name + " (team " + teamNumber + ")";
    }

    // --- Writing equals ---
    // Two robots are equal if they have the same name and team number.
    // The parameter has to be Object, or it isn't an override.
    @Override
    public boolean equals(Object o) {
        if (o instanceof Robot other) {
            return name.equals(other.name) && teamNumber == other.teamNumber;
        }
        return false;
    }
}
