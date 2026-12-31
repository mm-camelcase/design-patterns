// Two lines meet at one junction. Each train knows the control room, and no other train.

class ControlRoom {
    private final Queue<Train> waiting = new ArrayDeque<>();
    private Train holder; // null while the junction is free

    boolean request(Train train) {
        if (holder == null) {
            holder = train;
            return true;
        }
        waiting.add(train);
        return false;
    }

    void release(Train train) {
        if (train != holder) return;
        holder = null;
        if (!waiting.isEmpty()) {
            holder = waiting.remove();
            holder.go();
        }
    }
}

class Train {
    private final String name;
    private final ControlRoom control;

    Train(String name, ControlRoom control) {
        this.name = name;
        this.control = control;
    }

    void ask() {
        var answer = control.request(this) ? "go" : "wait";
        IO.println(name + " asks for the junction: " + answer);
    }

    void go() {
        IO.println(name + " is told: go");
    }

    void reportClear() {
        IO.println(name + " is clear of the junction");
        control.release(this);
    }
}

void main() {
    var control = new ControlRoom();
    var r1 = new Train("R1", control);
    var b1 = new Train("B1", control);

    r1.ask();
    b1.ask();
    r1.reportClear();
    b1.reportClear();

    var r2 = new Train("R2", control); // a third train
    r2.ask();
}
