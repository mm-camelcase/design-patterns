// The control room gives two orders, then takes them back, newest first. It never looks inside one.

record Order(String name, Supplier<String> run, Supplier<String> undo) {}

class ControlRoom {
    private final Deque<Order> log = new ArrayDeque<>();

    void run(Order order) {
        IO.println(order.name() + ": " + order.run().get());
        log.push(order);
    }

    void undo() {
        var order = log.pop();
        IO.println("undo: " + order.undo().get());
    }
}

class RedLine {
    private final List<String> stations = List.of("Park", "Central", "Mill", "Harbour");
    private final Set<String> skipped = new HashSet<>();
    private String r1 = "running";

    String hold() {
        r1 = "held";
        return "R1 is " + r1;
    }

    String release() {
        r1 = "running";
        return "R1 is " + r1;
    }

    String skip(String station) {
        skipped.add(station);
        return stops();
    }

    String restore(String station) {
        skipped.remove(station);
        return stops();
    }

    private String stops() {
        var stops = stations.stream().filter(station -> !skipped.contains(station));
        return "stops are " + stops.collect(Collectors.joining(", "));
    }
}

void main() {
    var line = new RedLine();
    var controlRoom = new ControlRoom();

    var hold = new Order("hold R1 at Park", line::hold, line::release);
    controlRoom.run(hold);

    var skip = new Order("skip Mill",
            () -> line.skip("Mill"),
            () -> line.restore("Mill"));
    controlRoom.run(skip);

    controlRoom.undo();
    controlRoom.undo();
}
