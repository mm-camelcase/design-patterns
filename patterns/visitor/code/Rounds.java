// Three jobs on one stretch of line: an inspection, a list of its stations, the length of its track.
// Each job is written once, outside the parts. It is handed every part, and the kind picks what is done.

// The kinds of part. None of them knows about any job.
sealed interface Part {}
record Station(String name, int platforms) implements Part {}
record Track(int km) implements Part {}
record Junction() implements Part {}

// A job is handed one part at a time, and keeps its own tally.
interface Job {
    void visit(Part part);
    String result();
}

class Inspection implements Job {
    private int total;

    public void visit(Part part) {
        switch (part) {
            case Station s -> add(s.name(), 2 * s.platforms());
            case Track t -> add("track", t.km());
            case Junction _ -> add("junction", 5);
        }
    }

    private void add(String where, int hours) {
        total += hours;
        IO.println("Inspect " + where + ": " + hours + " hours");
    }

    public String result() { return "Inspection: " + total + " hours"; }
}

class StationList implements Job {
    private final List<String> names = new ArrayList<>();

    public void visit(Part part) {
        switch (part) {
            case Station s -> names.add(s.name());
            case Track _, Junction _ -> {}
        }
    }

    public String result() { return "Stations: " + String.join(", ", names); }
}

// Written later. No part was opened for it.
class TrackLength implements Job {
    private int total;

    public void visit(Part part) {
        switch (part) {
            case Track t -> total += t.km();
            case Station _, Junction _ -> {}
        }
    }

    public String result() { return "Track: " + total + " km"; }
}

void walk(List<Part> line, Job job) {
    for (Part part : line) job.visit(part);
    IO.println(job.result());
}

void main() {
    List<Part> line = List.of(new Station("Mill", 2), new Track(2), new Junction(),
            new Track(3), new Station("Harbour", 3));
    walk(line, new Inspection());
    walk(line, new StationList());
    walk(line, new TrackLength());
}
