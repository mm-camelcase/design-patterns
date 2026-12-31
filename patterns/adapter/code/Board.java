// The departure board shows the next arrival from any feed that answers in its terms.
// The bus company's feed answers in other terms, so an adapter goes between them.

record Arrival(String line, int minutes) {}

interface Feed {
    Arrival nextArrival();
}

class DepartureBoard {
    void show(Feed feed) {
        var next = feed.nextArrival();
        IO.println(next.line() + ": " + next.minutes() + " min");
    }
}

class TrainFeed implements Feed {
    public Arrival nextArrival() {
        return new Arrival("Red", 3);
    }
}

// The bus company's code, not ours to change.
record BusDue(int route, int seconds) {}

class BusFeed {
    private final Queue<BusDue> due = new ArrayDeque<>(
            List.of(new BusDue(42, 240), new BusDue(7, 150)));

    BusDue nextBusDue() {
        return due.remove();
    }
}

// Ours again.
record BusAdapter(BusFeed busFeed) implements Feed {
    public Arrival nextArrival() {
        var bus = busFeed.nextBusDue();
        var minutes = Math.ceilDiv(bus.seconds(), 60); // rounded up
        return new Arrival("Bus " + bus.route(), minutes);
    }
}

void main() {
    var board = new DepartureBoard();
    board.show(new TrainFeed());

    var busFeed = new BusFeed();
    var buses = new BusAdapter(busFeed);
    board.show(buses);
    board.show(buses);
}
