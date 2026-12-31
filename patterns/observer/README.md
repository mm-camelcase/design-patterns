# Observer

**One object announces. It does not know who is listening.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/observer/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=0"><img src="steps/1.png" width="390" alt="Park."></a></p>

A train pulls into Park. The departure board, the control room and the timetable all need to know. Next month the gates will too. The station should not have to know who they all are.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=3"><img src="steps/4.png" width="390" alt="Park. Red 09:14. 1 board, 2 control, 3 timetable"></a></p>

**Everyone on the list is told.** The station tells everyone on its list, in order. It does not know what each one does with the news.

<details>
<summary>All six steps</summary>

**1. The problem.** A train pulls into Park. The departure board, the control room and the timetable all need to know. Next month the gates will too. The station should not have to know who they all are.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=0"><img src="steps/1.png" width="390" alt="Park."></a></p>

**2. The idea.** The station keeps a list. Whoever wants to know joins it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=1"><img src="steps/2.png" width="390" alt="Park. 1 board, 2 control, 3 timetable"></a></p>

**3. A train arrives.** A Red line train pulls in. The station announces it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=2"><img src="steps/3.png" width="390" alt="Park. Red 09:14. 1 board, 2 control, 3 timetable"></a></p>

**4. Everyone on the list is told.** The station tells everyone on its list, in order. It does not know what each one does with the news.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=3"><img src="steps/4.png" width="390" alt="Park. Red 09:14. 1 board, 2 control, 3 timetable"></a></p>

**5. The board leaves.** The board is switched off for repair, so it leaves the list. Who will hear about the next train?

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=4"><img src="steps/5.png" width="390" alt="Park. Red 09:14. 1 control, 2 timetable"></a></p>

**6. The next train.** Only the two still on the list. Nothing in the station changed.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=5"><img src="steps/6.png" width="390" alt="Park. Blue 09:20. 1 control, 2 timetable"></a></p>

</details>

## How the languages differ

The idea is the same in all three. What changes is how much of it the language already gives you.

- **Java.** The list needs a type, so the listener's role gets a name. The compiler then checks every listener before the program runs.
- **Python.** No named role is needed. Any function can go on the list, so each thing hands over one of its own methods.
- **JavaScript.** The list and the loop are built into Node.js. You write who listens, who stops, and when to announce.

<details>
<summary>Java: <code>code/Arrivals.java</code></summary>

```java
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
```

</details>

<details>
<summary>Python: <code>code/arrivals.py</code></summary>

```python
"""A train arrives at a station. Whoever asked to be told, is told."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Arrival:
    line: str
    station: str
    time: str


type Listener = Callable[[Arrival], None]


class Station:
    def __init__(self, name: str) -> None:
        self.name = name
        self._listeners: list[Listener] = []

    def subscribe(self, listener: Listener) -> None:
        self._listeners.append(listener)

    def unsubscribe(self, listener: Listener) -> None:
        self._listeners.remove(listener)

    def arrive(self, line: str, time: str) -> None:
        print(f"{self.name}: {line} train in at {time}")
        arrival = Arrival(line, self.name, time)
        for listener in tuple(self._listeners):
            listener(arrival)


class DepartureBoard:
    def show(self, arrival: Arrival) -> None:
        print(f"  board: {arrival.line} train at {arrival.station}, {arrival.time}")


class ControlRoom:
    def log(self, arrival: Arrival) -> None:
        print(f"  control: {arrival.line} at {arrival.station} logged")


class Timetable:
    def tick(self, arrival: Arrival) -> None:
        print(f"  timetable: {arrival.time} {arrival.line} ticked")


def main() -> None:
    park = Station("Park")
    board = DepartureBoard()
    control = ControlRoom()
    timetable = Timetable()

    park.subscribe(board.show)
    park.subscribe(control.log)
    park.subscribe(timetable.tick)
    park.arrive("Red", "09:14")

    park.unsubscribe(board.show)  # the board is switched off for repair
    park.arrive("Blue", "09:20")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/arrivals.mjs</code></summary>

```javascript
// A train arrives at a station. Whoever asked to be told, is told.
import { EventEmitter } from 'node:events';

class Station extends EventEmitter {
  constructor(name) {
    super();
    this.name = name;
  }

  arrive(line, time) {
    console.log(`${this.name}: ${line} train in at ${time}`);
    this.emit('arrival', { line, station: this.name, time });
  }
}

class DepartureBoard {
  show = (arrival) => {
    console.log(`  board: ${arrival.line} train at ${arrival.station}, ${arrival.time}`);
  };
}

class ControlRoom {
  log = (arrival) => {
    console.log(`  control: ${arrival.line} at ${arrival.station} logged`);
  };
}

class Timetable {
  tick = (arrival) => {
    console.log(`  timetable: ${arrival.time} ${arrival.line} ticked`);
  };
}

const park = new Station('Park');
const board = new DepartureBoard();
const control = new ControlRoom();
const timetable = new Timetable();

park.on('arrival', board.show);
park.on('arrival', control.log);
park.on('arrival', timetable.tick);
park.arrive('Red', '09:14');

park.off('arrival', board.show); // the board is switched off for repair
park.arrive('Blue', '09:20');
```

</details>

## Use it when

- Several things must react to one event, and which things changes over time.
- The one that announces should not depend on the ones that react.
- Things need to join or leave while the program is running, as the board did.

## Skip it when

- Only one thing ever reacts, and that will not change. A plain call is simpler.
- The order of reactions matters. Here the order is whoever joined first, and nothing in the station's code shows it.
- You need to see from the code who reacts. The station's call names nobody.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Arrivals.java
```

```bash
python3 code/arrivals.py
```

```bash
node code/arrivals.mjs
```

```text
Park: Red train in at 09:14
  board: Red train at Park, 09:14
  control: Red at Park logged
  timetable: 09:14 Red ticked
Park: Blue train in at 09:20
  control: Blue at Park logged
  timetable: 09:20 Blue ticked
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/observer/page/), or open [`page/index.html`](page/index.html) from a clone.

When the gates were added, nothing inside the station changed. Without the list, the station had to change in all three languages. Every step was recorded from the real program, run on OpenJDK 27.0.1, Python 3.15.3, Node.js 26.15.1.
