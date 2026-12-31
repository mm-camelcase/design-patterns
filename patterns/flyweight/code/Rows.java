// A day's 20,000 timetable rows, built twice. First each row makes its own station and line.
// Then the rows ask a pool, which makes each one once and hands it back to every row that asks.

record Station(String name, int platforms) {
    Station(String name) {
        this(name, 2);
    }
}

record Line(String name, int cars) {
    Line(String name) {
        this(name, 8);
    }
}

class Pool {
    private final Map<String, Station> stations = new HashMap<>();
    private final Map<String, Line> lines = new HashMap<>();

    Station station(String name) {
        return stations.computeIfAbsent(name, Station::new);
    }

    Line line(String name) {
        return lines.computeIfAbsent(name, Line::new);
    }
}

record Row(LocalTime time, Station station, Line line) {
    @Override
    public String toString() {
        return time + " " + station.name() + " " + line.name();
    }
}

final List<String> LINES = List.of("Red", "Blue", "Green", "Amber", "Purple", "Grey");

List<Row> build(Function<String, Station> station, Function<String, Line> line) {
    return IntStream.range(0, 20_000).mapToObj(i -> new Row(
            LocalTime.of(5, 0).plusMinutes(i % 1140),
            station.apply("S%02d".formatted(i % 40 + 1)),
            line.apply(LINES.get(i % 6))
    )).toList();
}

// The very same object counts once.
int objects(List<Row> rows) {
    var seen = new IdentityHashMap<Object, Boolean>();
    for (var row : rows) {
        seen.put(row.station(), true);
        seen.put(row.line(), true);
    }
    return seen.size();
}

void main() {
    var plain = build(Station::new, Line::new);
    IO.println("plain: " + plain.size() + " rows, " + objects(plain) + " station and line objects");

    var pool = new Pool();
    var rows = build(pool::station, pool::line);
    IO.println("shared: " + rows.size() + " rows, " + objects(rows) + " station and line objects");

    IO.println("row 6: " + rows.get(6));
    var same = rows.get(0).line() == rows.get(6).line();
    IO.println("rows 0 and 6 share one Red: " + same);
}
