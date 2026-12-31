// Disruption: the service plan changes fast, then goes back exactly as it was.
// In between, the control room holds a snapshot of the plan and never reads it.
import java.util.ArrayList;
import java.util.List;

class ControlRoom {
    void main() {
        var plan = new Plan(12, List.of("Park", "Central", "Mill", "Harbour"));
        IO.println(plan);
        var snapshot = plan.save();

        plan.changeTrains(6);
        plan.skip("Mill");
        IO.println(plan);

        plan.restore(snapshot);
        IO.println(plan);
    }
}

class Plan {
    private int trains; // an hour
    private List<String> stops; // in order

    Plan(int trains, List<String> stops) {
        this.trains = trains;
        this.stops = new ArrayList<>(stops);
    }

    void changeTrains(int trains) {
        this.trains = trains;
    }

    void skip(String stop) {
        stops.remove(stop);
    }

    // Only Plan can read what is in here.
    static class Snapshot {
        private final int trains;
        private final List<String> stops;

        private Snapshot(Plan plan) {
            trains = plan.trains;
            stops = List.copyOf(plan.stops);
        }
    }

    Snapshot save() {
        return new Snapshot(this);
    }

    void restore(Snapshot snapshot) {
        trains = snapshot.trains;
        stops = new ArrayList<>(snapshot.stops);
    }

    @Override
    public String toString() {
        return "plan: " + trains + " trains an hour"
                + ", stops " + String.join(", ", stops);
    }
}
