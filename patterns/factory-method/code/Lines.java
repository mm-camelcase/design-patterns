// Adding a train goes the same way on every line. Only the making differs, and each kind of line writes it.

interface Train {
    String name();
    String kind();
    int doors();
}

record MetroTrain(String name) implements Train {
    public String kind() { return "a metro train"; }
    public int doors() { return 6; }
}

record Tram(String name) implements Train {
    public String kind() { return "a tram"; }
    public int doors() { return 3; }
}

abstract class Line {
    private final String name;

    Line(String name) {
        this.name = name;
    }

    final void addTrain(String trainName) {
        IO.println(name + " line needs a train");
        // Names no kind of train. It asks the line.
        Train train = makeTrain(trainName);
        IO.println(train.name() + " is " + train.kind());
        IO.println(train.name() + ": " + train.doors() + " doors checked");
        IO.println(train.name() + " enters service on the " + name + " line");
    }

    abstract Train makeTrain(String trainName);
}

class MetroLine extends Line {
    MetroLine(String name) {
        super(name);
    }

    @Override
    Train makeTrain(String trainName) {
        return new MetroTrain(trainName);
    }
}

class TramLine extends Line {
    TramLine(String name) {
        super(name);
    }

    @Override
    Train makeTrain(String trainName) {
        return new Tram(trainName);
    }
}

void main() {
    new MetroLine("Amber").addTrain("A2");
    new TramLine("Green").addTrain("T5");
}
