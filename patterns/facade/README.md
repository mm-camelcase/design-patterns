# Facade

**Put one simple door in front of several parts.**

[Design patterns](../../README.md) · Structural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/facade/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=0"><img src="steps/1.png" width="390" alt="App and Kiosk each ask Routes, Timetable, Fares, one after another. Every caller repeats this."></a></p>

Planning a trip takes three services. The route finder must go first, because the other two need its answer. Every screen that plans a trip has to repeat all of it.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=4"><img src="steps/5.png" width="390" alt="The app asked the door: Park to Harbour after 09:00. Behind the door: Routes via Central, Red, 14 minutes. Timetable 09:04. Fares 3.00. The app got back: Park to Harbour: leave 09:04, arrive 09:18, 3.00"></a></p>

**Then the fare, and one answer.** The fare is worked out, and the three results go back to the app as one answer.

<details>
<summary>All six steps</summary>

**1. The problem.** Planning a trip takes three services. The route finder must go first, because the other two need its answer. Every screen that plans a trip has to repeat all of it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=0"><img src="steps/1.png" width="390" alt="App and Kiosk each ask Routes, Timetable, Fares, one after another. Every caller repeats this."></a></p>

**2. One front door.** The app asks one question at one door: plan Park to Harbour after 09:00. It does not know what stands behind the door.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=1"><img src="steps/2.png" width="390" alt="The app asked the door: Park to Harbour after 09:00. Behind the door: Routes not asked yet. Timetable not asked yet. Fares not asked yet. No answer yet."></a></p>

**3. Behind the door: the route.** The door asks the route finder first: via Central, starting on the Red line, 14 minutes.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=2"><img src="steps/3.png" width="390" alt="The app asked the door: Park to Harbour after 09:00. Behind the door: Routes via Central, Red, 14 minutes. Timetable not asked yet. Fares not asked yet. No answer yet."></a></p>

**4. Then the time.** The timetable needs what the route finder said. The next Red train from Park leaves at 09:04.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=3"><img src="steps/4.png" width="390" alt="The app asked the door: Park to Harbour after 09:00. Behind the door: Routes via Central, Red, 14 minutes. Timetable 09:04. Fares not asked yet. No answer yet."></a></p>

**5. Then the fare, and one answer.** The fare is worked out, and the three results go back to the app as one answer.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=4"><img src="steps/5.png" width="390" alt="The app asked the door: Park to Harbour after 09:00. Behind the door: Routes via Central, Red, 14 minutes. Timetable 09:04. Fares 3.00. The app got back: Park to Harbour: leave 09:04, arrive 09:18, 3.00"></a></p>

**6. Ask again.** A second trip costs the app one more line. If a service behind the door changes, only the door needs to know.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=5"><img src="steps/6.png" width="390" alt="The app asked the door: Mill to Harbour after 09:05. Behind the door: Routes direct, Blue, 12 minutes. Timetable 09:10. Fares 2.00. The app got back: Mill to Harbour: leave 09:10, arrive 09:22, 2.00"></a></p>

</details>

## How the languages differ

The door does the same small job in all three: ask three services in order, then hand back one line. What differs is how far each language goes to stop callers walking round it.

- **Java.** The door is a small class that holds the three services and has one method. In one file, as here, nothing is hidden. In a package of their own, with only the door marked public, the compiler refuses outside code that calls a service.
- **Python.** The door is one function, with the services beside it. Their names start with an underscore, which asks other files to leave them alone. It is only a request: outside code can still import one and call it.
- **JavaScript.** The door is one function, and the only name the file exports. Outside code that tries to import a service fails before any of its lines run.

<details>
<summary>Java: <code>code/Trips.java</code></summary>

```java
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
```

</details>

<details>
<summary>Python: <code>code/trips.py</code></summary>

```python
"""Planning a trip takes three services. The app asks one door, and the door asks the three."""

from itertools import pairwise
from typing import NamedTuple


class Route(NamedTuple):
    stops: list[str]
    line: str
    minutes: int


_ROUTES = {
    "Park to Harbour": Route(["Park", "Central", "Harbour"], "Red", 14),
    "Mill to Harbour": Route(["Mill", "Harbour"], "Blue", 12),
}
# The first train past the hour, then one every ten minutes.
_FIRST = {"Red from Park": 4, "Blue from Mill": 0}
# In pence: 1.00, and 1.00 more for each zone crossed.
_ZONES = {"Park": 3, "Central": 2, "Mill": 2, "Harbour": 1}


def _find_route(start: str, finish: str) -> Route:
    return _ROUTES[f"{start} to {finish}"]


def _next_train(line: str, start: str, after: int) -> int:
    return after + (_FIRST[f"{line} from {start}"] - after) % 10


def _fare(stops: list[str]) -> int:
    return 100 + 100 * sum(abs(_ZONES[a] - _ZONES[b]) for a, b in pairwise(stops))


def _clock(minutes: int) -> str:
    return f"{minutes // 60 % 24:02}:{minutes % 60:02}"


# The door.
def plan_trip(start: str, finish: str, after: int) -> str:
    route = _find_route(start, finish)
    leave = _next_train(route.line, start, after)
    fare = _fare(route.stops)
    return (f"{start} to {finish}: "
            f"leave {_clock(leave)}, "
            f"arrive {_clock(leave + route.minutes)}, "
            f"{fare // 100}.{fare % 100:02}")


def main() -> None:
    # Times are minutes after midnight.
    print(plan_trip("Park", "Harbour", 9 * 60))
    print(plan_trip("Mill", "Harbour", 9 * 60 + 5))


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/trips.mjs</code></summary>

```javascript
// Planning a trip takes three services. The app asks one door, and the door asks the three.

const routes = {
  'Park to Harbour': { stops: ['Park', 'Central', 'Harbour'], line: 'Red', minutes: 14 },
  'Mill to Harbour': { stops: ['Mill', 'Harbour'], line: 'Blue', minutes: 12 },
};
const findRoute = (start, finish) => routes[`${start} to ${finish}`];

// The first train past the hour, then one every ten minutes.
const first = { 'Red from Park': 4, 'Blue from Mill': 0 };
function nextTrain(line, start, after) {
  const due = first[`${line} from ${start}`];
  return after + (due - after % 10 + 10) % 10;
}

// In pence: 1.00, and 1.00 more for each zone crossed.
const zones = { Park: 3, Central: 2, Mill: 2, Harbour: 1 };
function fareFor(stops) {
  let pence = 100;
  for (let i = 1; i < stops.length; i++)
    pence += 100 * Math.abs(zones[stops[i]] - zones[stops[i - 1]]);
  return pence;
}

const two = n => String(Math.floor(n)).padStart(2, '0');
const clock = minutes => `${two(minutes / 60 % 24)}:${two(minutes % 60)}`;

// The door.
export function planTrip(start, finish, after) {
  const route = findRoute(start, finish);
  const leave = nextTrain(route.line, start, after);
  const fare = fareFor(route.stops);
  return `${start} to ${finish}: `
    + `leave ${clock(leave)}, `
    + `arrive ${clock(leave + route.minutes)}, `
    + (fare / 100).toFixed(2);
}

// Times are minutes after midnight.
console.log(planTrip('Park', 'Harbour', 9 * 60));
console.log(planTrip('Mill', 'Harbour', 9 * 60 + 5));
```

</details>

## Use it when

- Several parts must be used together, in a set order, and most callers want the usual result.
- You want one place to change when those parts change.

## Skip it when

- There is one part behind the door. Then the door adds a step and nothing else.
- Callers need what the parts can do beyond the usual. Leave them free to go to the parts.
- The door keeps growing. A door that leads everywhere hides nothing.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Trips.java
```

```bash
python3 code/trips.py
```

```bash
node code/trips.mjs
```

```text
Park to Harbour: leave 09:04, arrive 09:18, 3.00
Mill to Harbour: leave 09:10, arrive 09:22, 2.00
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/facade/page/), or open [`page/index.html`](page/index.html) from a clone.

The app made one call for each trip. Three services ran in order behind it, and the app never named one of them. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
