// A line keeps its stations to itself and hands out walkers. Each gives the next station when asked.

record Station(String name, boolean express) {}

class Line implements Iterable<Station> {
    private final List<Station> stations;

    Line(Station... stations) {
        this.stations = List.of(stations);
    }

    public Iterator<Station> iterator() {
        return stations.iterator(); // forwards
    }

    Iterable<Station> express() {
        return () -> stations.stream()
                .filter(Station::express)
                .iterator();
    }

    Iterable<Station> backwards() {
        return stations.reversed();
    }
}

// The one loop. It asks for the next station until there are no more.
void walk(String label, Iterable<Station> stations) {
    for (var station : stations) {
        IO.println(label + ": " + station.name());
    }
}

void main() {
    var line = new Line(
            new Station("Park", true),
            new Station("Grove", false),
            new Station("Central", true),
            new Station("Mill", false),
            new Station("Harbour", true));

    walk("forwards", line);
    walk("express", line.express());

    // Two walkers on one line, each asked by hand.
    var forwards = line.iterator();
    var backwards = line.backwards().iterator();
    IO.println("two walkers: " + forwards.next().name() + " and " + backwards.next().name());
    IO.println("two walkers: " + forwards.next().name() + " and " + backwards.next().name());
}
