// A train arrives at a station. Whoever asked to be told, is told.

record Arrival(String line, String station, String time) {}

interface ArrivalListener {
    void trainArrived(Arrival arrival);
}

class Station {
    private final String name;
    private final List<ArrivalListener> listeners = new ArrayList<>();

    Station(String name) {
        this.name = name;
    }

    void subscribe(ArrivalListener listener) {
        listeners.add(listener);
    }

    void unsubscribe(ArrivalListener listener) {
        listeners.remove(listener);
    }

    void arrive(String line, String time) {
        IO.println(name + ": " + line + " train in at " + time);
        var arrival = new Arrival(line, name, time);
        for (var listener : List.copyOf(listeners)) {
            listener.trainArrived(arrival);
        }
    }
}

class DepartureBoard implements ArrivalListener {
    public void trainArrived(Arrival a) {
        IO.println("  board: " + a.line() + " train at " + a.station() + ", " + a.time());
    }
}

class ControlRoom implements ArrivalListener {
    public void trainArrived(Arrival a) {
        IO.println("  control: " + a.line() + " at " + a.station() + " logged");
    }
}

class Timetable implements ArrivalListener {
    public void trainArrived(Arrival a) {
        IO.println("  timetable: " + a.time() + " " + a.line() + " ticked");
    }
}

void main() {
    var park = new Station("Park");
    var board = new DepartureBoard();
    var control = new ControlRoom();
    var timetable = new Timetable();

    park.subscribe(board);
    park.subscribe(control);
    park.subscribe(timetable);
    park.arrive("Red", "09:14");

    park.unsubscribe(board); // the board is switched off for repair
    park.arrive("Blue", "09:20");
}
