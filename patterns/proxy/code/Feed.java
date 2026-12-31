// A board asks a slow feed for the next train, by way of a stand-in that keeps each answer.

record Train(String line, int minutes) {}

interface Feed {
    Train nextTrain(String station);
}

class LiveFeed implements Feed {
    private final Map<String, Train> trains = Map.of(
            "Park", new Train("Red", 3),
            "Harbour", new Train("Blue", 6));
    int asked = 0;

    public Train nextTrain(String station) {
        IO.println("feed asked: " + station);
        asked++; // one more slow trip
        return trains.get(station);
    }
}

class StandIn implements Feed {
    private final Feed feed;
    private final Map<String, Train> memory = new HashMap<>();

    StandIn(Feed feed) {
        this.feed = feed;
    }

    public Train nextTrain(String station) {
        var train = memory.get(station);
        if (train == null) {
            train = feed.nextTrain(station);
            memory.put(station, train);
        }
        return train;
    }
}

class Board {
    private final Feed feed;

    Board(Feed feed) {
        this.feed = feed;
    }

    void show(String station) {
        var train = feed.nextTrain(station);
        IO.println(station + ": " + train.line()
                + " in " + train.minutes() + " min");
    }
}

void main() {
    var live = new LiveFeed();
    var board = new Board(new StandIn(live));
    var questions = List.of("Park", "Park", "Harbour");
    for (var station : questions) {
        board.show(station);
    }
    IO.println(questions.size() + " questions, "
            + "feed asked " + live.asked + " times");
}
