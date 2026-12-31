// Planning a trip takes three services. The app asks one door, and the door asks the three.

record Route(List<String> stops, String line, int minutes) {}

class Routes {
    private final Map<String, Route> known = Map.of(
            "Park to Harbour", new Route(List.of("Park", "Central", "Harbour"), "Red", 14),
            "Mill to Harbour", new Route(List.of("Mill", "Harbour"), "Blue", 12));

    Route find(String start, String finish) {
        return known.get(start + " to " + finish);
    }
}

class Timetable { // the first train past the hour, then one every ten minutes
    private final Map<String, Integer> first = Map.of("Red from Park", 4, "Blue from Mill", 0);

    LocalTime next(String line, String start, LocalTime after) {
        var due = first.get(line + " from " + start);
        return after.plusMinutes(Math.floorMod(due - after.getMinute(), 10));
    }
}

class Fares { // in pence: 1.00, and 1.00 more for each zone crossed
    private final Map<String, Integer> zones = Map.of("Park", 3, "Central", 2, "Mill", 2, "Harbour", 1);

    int price(List<String> stops) {
        var pence = 100;
        for (var i = 1; i < stops.size(); i++)
            pence += 100 * Math.abs(zones.get(stops.get(i)) - zones.get(stops.get(i - 1)));
        return pence;
    }
}

class TripPlanner { // the door
    private final Routes routes = new Routes();
    private final Timetable timetable = new Timetable();
    private final Fares fares = new Fares();

    String planTrip(String start, String finish, LocalTime after) {
        var route = routes.find(start, finish);
        var leave = timetable.next(route.line(), start, after);
        var fare = fares.price(route.stops());
        return "%s to %s: leave %s, arrive %s, %s"
                .formatted(start, finish, leave,
                        leave.plusMinutes(route.minutes()),
                        money(fare));
    }

    private String money(int pence) {
        return "%d.%02d".formatted(pence / 100, pence % 100);
    }
}

void main() {
    var planner = new TripPlanner();
    IO.println(planner.planTrip("Park", "Harbour", LocalTime.of(9, 0)));
    IO.println(planner.planTrip("Mill", "Harbour", LocalTime.of(9, 5)));
}
