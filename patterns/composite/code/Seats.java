// How many seats? A car, a unit and a train all take the same question.

interface Part {
    String name();
    int seats();
}

record Car(String name, int seats) implements Part {}

// A unit is a group of cars. A train is a group of units.
class Group implements Part {
    private final String name;
    private final List<Part> parts;

    Group(String name, Part... parts) {
        this.name = name;
        this.parts = new ArrayList<>(List.of(parts));
    }

    public String name() {
        return name;
    }

    public int seats() {
        return parts.stream().mapToInt(Part::seats).sum();
    }

    void add(Part part) {
        parts.add(part);
    }
}

void ask(Part part) {
    IO.println(part.name() + ": " + part.seats() + " seats");
}

void main() {
    var carA1 = new Car("car A1", 40);
    var unitA = new Group("unit A",
            carA1, new Car("car A2", 56), new Car("car A3", 40));
    var unitB = new Group("unit B",
            new Car("car B1", 40), new Car("car B2", 56));
    var train = new Group("train", unitA, unitB);

    ask(carA1);
    ask(unitA);
    ask(train);

    unitB.add(new Car("car B3", 40));
    ask(train);
}
