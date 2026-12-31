# Command

**Turn an action into an object you can keep, queue and undo.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/command/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=0"><img src="steps/1.png" width="390" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is held. Stops are Park, Central, Harbour. The control room kept no note of what was done, or in what order."></a></p>

The control room holds trains and skips stations. A controller who makes a mistake needs to take the last order back. A plain call leaves nothing behind to take back.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=4"><img src="steps/5.png" width="390" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is held. Stops are Park, Central, Mill, Harbour. On the log, newest first: hold R1 at Park. undo: stops are Park, Central, Mill, Harbour"></a></p>

**Undo.** Undo takes the newest order off the log and asks it to reverse itself. The control room never needs to know what the order was.

<details>
<summary>All six steps</summary>

**1. The problem.** The control room holds trains and skips stations. A controller who makes a mistake needs to take the last order back. A plain call leaves nothing behind to take back.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=0"><img src="steps/1.png" width="390" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is held. Stops are Park, Central, Harbour. The control room kept no note of what was done, or in what order."></a></p>

**2. An order you can hold.** "Hold R1 at Park" is made as an object. It knows how to do the job and how to reverse it. Nothing has happened to the train yet.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=1"><img src="steps/2.png" width="390" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is running. Stops are Park, Central, Mill, Harbour. The control room has the order hold R1 at Park, not yet run. The log is empty."></a></p>

**3. Run it, and keep it.** The control room runs the order and puts it on the log. R1 is held at Park.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=2"><img src="steps/3.png" width="390" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is held. Stops are Park, Central, Mill, Harbour. On the log, newest first: hold R1 at Park. hold R1 at Park: R1 is held"></a></p>

**4. A second order.** "Skip Mill" is a different job, made and run in the same way. It goes on top of the log.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=3"><img src="steps/4.png" width="390" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is held. Stops are Park, Central, Harbour. On the log, newest first: skip Mill, hold R1 at Park. skip Mill: stops are Park, Central, Harbour"></a></p>

**5. Undo.** Undo takes the newest order off the log and asks it to reverse itself. The control room never needs to know what the order was.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=4"><img src="steps/5.png" width="390" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is held. Stops are Park, Central, Mill, Harbour. On the log, newest first: hold R1 at Park. undo: stops are Park, Central, Mill, Harbour"></a></p>

**6. Undo again.** The hold is reversed. The log is empty, and the line is as it began.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=5"><img src="steps/6.png" width="390" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is running. Stops are Park, Central, Mill, Harbour. The log is empty. undo: R1 is running"></a></p>

</details>

## How the languages differ

Running an action later is free in all three: a function is already an action you can keep. Undo needs more, because two actions must travel together. What differs is what holds the pair.

- **Java.** One named type for the order: a record that holds the two actions. A Java method must say the type of what it is given, so the pair gets a name. The textbook form, one class for each kind of order, would have added two more types and printed the same lines.
- **Python.** One named type again: a small dataclass that holds the two actions. The method line.hold, without its brackets, is already an action tied to its line.
- **JavaScript.** No named type. Each order is an object written on the spot, with a name and two arrow functions. A method passed on its own would forget the line it belongs to, so each action is wrapped in an arrow.

<details>
<summary>Java: <code>code/Orders.java</code></summary>

```java
// The control room gives two orders, then takes them back, newest first. It never looks inside one.

record Order(String name, Supplier<String> run, Supplier<String> undo) {}

class ControlRoom {
    private final Deque<Order> log = new ArrayDeque<>();

    void run(Order order) {
        IO.println(order.name() + ": " + order.run().get());
        log.push(order);
    }

    void undo() {
        var order = log.pop();
        IO.println("undo: " + order.undo().get());
    }
}

class RedLine {
    private final List<String> stations = List.of("Park", "Central", "Mill", "Harbour");
    private final Set<String> skipped = new HashSet<>();
    private String r1 = "running";

    String hold() {
        r1 = "held";
        return "R1 is " + r1;
    }

    String release() {
        r1 = "running";
        return "R1 is " + r1;
    }

    String skip(String station) {
        skipped.add(station);
        return stops();
    }

    String restore(String station) {
        skipped.remove(station);
        return stops();
    }

    private String stops() {
        var stops = stations.stream().filter(station -> !skipped.contains(station));
        return "stops are " + stops.collect(Collectors.joining(", "));
    }
}

void main() {
    var line = new RedLine();
    var controlRoom = new ControlRoom();

    var hold = new Order("hold R1 at Park", line::hold, line::release);
    controlRoom.run(hold);

    var skip = new Order("skip Mill",
            () -> line.skip("Mill"),
            () -> line.restore("Mill"));
    controlRoom.run(skip);

    controlRoom.undo();
    controlRoom.undo();
}
```

</details>

<details>
<summary>Python: <code>code/orders.py</code></summary>

```python
"""The control room gives two orders, then takes them back, newest first. It never looks inside one."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Order:
    name: str
    run: Callable[[], str]
    undo: Callable[[], str]


class ControlRoom:
    def __init__(self) -> None:
        self.log: list[Order] = []

    def run(self, order: Order) -> None:
        print(f"{order.name}: {order.run()}")
        self.log.append(order)

    def undo(self) -> None:
        order = self.log.pop()
        print(f"undo: {order.undo()}")


class RedLine:
    def __init__(self) -> None:
        self.stations = ["Park", "Central", "Mill", "Harbour"]
        self.skipped: set[str] = set()
        self.r1 = "running"

    def hold(self) -> str:
        self.r1 = "held"
        return f"R1 is {self.r1}"

    def release(self) -> str:
        self.r1 = "running"
        return f"R1 is {self.r1}"

    def skip(self, station: str) -> str:
        self.skipped.add(station)
        return self.stops()

    def restore(self, station: str) -> str:
        self.skipped.discard(station)
        return self.stops()

    def stops(self) -> str:
        return "stops are " + ", ".join(s for s in self.stations if s not in self.skipped)


def main() -> None:
    line = RedLine()
    control_room = ControlRoom()

    hold = Order("hold R1 at Park", run=line.hold, undo=line.release)
    control_room.run(hold)

    skip = Order(
        "skip Mill",
        run=lambda: line.skip("Mill"),
        undo=lambda: line.restore("Mill"),
    )
    control_room.run(skip)

    control_room.undo()
    control_room.undo()


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/orders.mjs</code></summary>

```javascript
// The control room gives two orders, then takes them back, newest first. It never looks inside one.

const controlRoom = {
  log: [],

  run(order) {
    console.log(`${order.name}: ${order.run()}`);
    this.log.push(order);
  },

  undo() {
    const order = this.log.pop();
    console.log(`undo: ${order.undo()}`);
  },
};

const redLine = {
  stations: ['Park', 'Central', 'Mill', 'Harbour'],
  skipped: new Set(),
  r1: 'running',

  hold() {
    this.r1 = 'held';
    return `R1 is ${this.r1}`;
  },

  release() {
    this.r1 = 'running';
    return `R1 is ${this.r1}`;
  },

  skip(station) {
    this.skipped.add(station);
    return this.stops();
  },

  restore(station) {
    this.skipped.delete(station);
    return this.stops();
  },

  stops() {
    return `stops are ${this.stations.filter((s) => !this.skipped.has(s)).join(', ')}`;
  },
};

const hold = {
  name: 'hold R1 at Park',
  run: () => redLine.hold(),
  undo: () => redLine.release(),
};
controlRoom.run(hold);

const skip = {
  name: 'skip Mill',
  run: () => redLine.skip('Mill'),
  undo: () => redLine.restore('Mill'),
};
controlRoom.run(skip);

controlRoom.undo();
controlRoom.undo();
```

</details>

## Use it when

- Actions must be undone, queued, logged or run later.
- The thing that starts an action should not know what it does.

## Skip it when

- You only need to run something later. Pass a function.
- The action cannot be reversed, like a train that has already left. An undo that cannot undo is worse than none.
- Saving the whole state before each change is simpler than reversing each one.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Orders.java
```

```bash
python3 code/orders.py
```

```bash
node code/orders.mjs
```

```text
hold R1 at Park: R1 is held
skip Mill: stops are Park, Central, Harbour
undo: stops are Park, Central, Mill, Harbour
undo: R1 is running
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/command/page/), or open [`page/index.html`](page/index.html) from a clone.

Two different orders were run, then undone in reverse. The control room never looked inside either. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
