// Saturday's timetable is copied from the weekday one, then changed. How deep did the copy go?

class Row {
    private String time;
    private final String line;

    Row(String time, String line) {
        this.time = time;
        this.line = line;
    }

    Row copy() {
        return new Row(time, line);
    }
}

class Timetable {
    private final List<Row> rows;

    Timetable(List<Row> rows) {
        this.rows = rows;
    }

    Timetable shallowCopy() {
        return new Timetable(new ArrayList<>(rows)); // a new list, the same rows
    }

    Timetable deepCopy() {
        var ownRows = rows.stream().map(Row::copy).toList();
        return new Timetable(ownRows); // a new list, new rows
    }

    String firstTrain() {
        return rows.getFirst().time;
    }

    void moveFirstTrain(String time) {
        rows.getFirst().time = time;
    }
}

Timetable weekdayTimetable() {
    return new Timetable(List.of(
            new Row("06:00", "Red"),
            new Row("06:10", "Blue"),
            new Row("06:20", "Red")));
}

void main() {
    var weekday = weekdayTimetable();
    IO.println("Weekday first train: " + weekday.firstTrain());
    var saturday = weekday.shallowCopy();
    saturday.moveFirstTrain("07:30");
    IO.println("Saturday first train: " + saturday.firstTrain());
    IO.println("Weekday first train: " + weekday.firstTrain());

    weekday = weekdayTimetable(); // start again
    IO.println("Weekday first train: " + weekday.firstTrain());
    saturday = weekday.deepCopy();
    saturday.moveFirstTrain("07:30");
    IO.println("Saturday first train: " + saturday.firstTrain());
    IO.println("Weekday first train: " + weekday.firstTrain());
}
