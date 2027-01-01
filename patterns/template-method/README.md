# Template Method

**Write the order of the steps once. Leave one step open.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/template-method/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=0"><img src="steps/1.png" width="390" alt="The five steps written out twice. Metro train: arrive, open doors, wait, close doors, depart. Tram: arrive, open doors, wait, depart, close doors. The tram departs with its doors open."></a></p>

Every stop goes arrive, open doors, wait, close doors, depart. If each kind of train writes out all five, the copies drift apart, and one day a train departs with its doors open.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=2"><img src="steps/3.png" width="390" alt="R1, a metro train, is at Park. Doors open: 1, 2, 3, 4, 5, 6. The stop has five steps, in order: arrive, open doors, wait, close doors, depart. Run so far: arrive, open doors. The metro train fills in open doors: all doors. R1 opens all 6 doors"></a></p>

**One step is left open.** How the doors open is the one thing the stop does not know. It asks the train. A metro train opens all six.

<details>
<summary>All six steps</summary>

**1. The problem.** Every stop goes arrive, open doors, wait, close doors, depart. If each kind of train writes out all five, the copies drift apart, and one day a train departs with its doors open.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=0"><img src="steps/1.png" width="390" alt="The five steps written out twice. Metro train: arrive, open doors, wait, close doors, depart. Tram: arrive, open doors, wait, depart, close doors. The tram departs with its doors open."></a></p>

**2. The order is written once.** The five steps of a stop live in one place. R1 arrives at Park and the stop begins. R1's own step has not run yet.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=1"><img src="steps/2.png" width="390" alt="R1, a metro train, is at Park. Doors open: none. The stop has five steps, in order: arrive, open doors, wait, close doors, depart. Run so far: arrive. The metro train fills in open doors: all doors. R1 arrives at Park"></a></p>

**3. One step is left open.** How the doors open is the one thing the stop does not know. It asks the train. A metro train opens all six.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=2"><img src="steps/3.png" width="390" alt="R1, a metro train, is at Park. Doors open: 1, 2, 3, 4, 5, 6. The stop has five steps, in order: arrive, open doors, wait, close doors, depart. Run so far: arrive, open doors. The metro train fills in open doors: all doors. R1 opens all 6 doors"></a></p>

**4. The rest is not the train's.** Wait, close the doors, depart. The stop runs these itself, the same way for every train.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=3"><img src="steps/4.png" width="390" alt="R1, a metro train, has left Park with its doors shut. The stop has five steps, in order: arrive, open doors, wait, close doors, depart. Run so far: arrive, open doors, wait, close doors, depart. The metro train fills in open doors: all doors. R1 departs"></a></p>

**5. A new kind writes one step.** A tram opens only the door where someone pressed the button. That is the only step the tram had to write.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=4"><img src="steps/5.png" width="390" alt="T4, a tram, is at Park. Doors open: 2. The stop has five steps, in order: arrive, open doors, wait, close doors, depart. Run so far: arrive, open doors. The tram fills in open doors: the door asked for. T4 opens door 2 only"></a></p>

**6. The order was never the tram's.** The tram's doors close before it departs. Nobody had to remember that: the tram wrote one step, and the order was already there.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=5"><img src="steps/6.png" width="390" alt="T4, a tram, has left Park with its doors shut. The stop has five steps, in order: arrive, open doors, wait, close doors, depart. Run so far: arrive, open doors, wait, close doors, depart. The tram fills in open doors: the door asked for. T4 departs"></a></p>

</details>

## How the languages differ

The order is written once in all three. What differs is when a missing step is noticed, and whether a kind of train can replace the order.

- **Java.** One final method holds the order, and each kind of train extends the class. Leave the step out, or try to replace the order, and it does not compile. The JDK's AbstractList works this way: write get and size, and searching and looping come with them.
- **Python.** The same shape, checked later. A kind of train without its step is noticed when you try to make one. A kind that replaces the order still runs, because @final is only a mark. The library's collections.abc.Sequence works this way too.
- **JavaScript.** No classes. The order is one function, and each kind of train is the step passed in to it. This is where Template Method and Strategy meet. It is by far the shortest, but a missing step is noticed only after the train has arrived. Java and Python can pass the step in too.

<details>
<summary>Java: <code>code/Stops.java</code></summary>

```java
// Every stop goes the same way. The order is written once. A kind of train writes one step.

abstract class Train {
    private final String name;

    Train(String name) {
        this.name = name;
    }

    final void stopAt(String station) {
        say("arrives at " + station);
        openDoors();
        say("waits 20 seconds");
        say("closes its doors");
        say("departs");
    }

    abstract void openDoors(); // the open step

    final void say(String what) {
        IO.println(name + " " + what);
    }
}

class MetroTrain extends Train {
    private final int doors;

    MetroTrain(String name, int doors) {
        super(name);
        this.doors = doors;
    }

    @Override
    void openDoors() {
        say("opens all " + doors + " doors");
    }
}

class Tram extends Train {
    private final int asked; // the door where someone pressed the button

    Tram(String name, int asked) {
        super(name);
        this.asked = asked;
    }

    @Override
    void openDoors() {
        say("opens door " + asked + " only");
    }
}

void main() {
    new MetroTrain("R1", 6).stopAt("Park");
    new Tram("T4", 2).stopAt("Park");
}
```

</details>

<details>
<summary>Python: <code>code/stops.py</code></summary>

```python
"""Every stop goes the same way. The order is written once. A kind of train writes one step."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import final


@dataclass
class Train(ABC):
    name: str

    @final
    def stop_at(self, station: str) -> None:
        self.say(f"arrives at {station}")
        self.open_doors()
        self.say("waits 20 seconds")
        self.say("closes its doors")
        self.say("departs")

    @abstractmethod
    def open_doors(self) -> None:
        """The one step left open."""

    @final
    def say(self, what: str) -> None:
        print(self.name, what)


@dataclass
class MetroTrain(Train):
    doors: int

    def open_doors(self) -> None:
        self.say(f"opens all {self.doors} doors")


@dataclass
class Tram(Train):
    asked: int  # the door where someone pressed the button

    def open_doors(self) -> None:
        self.say(f"opens door {self.asked} only")


def main() -> None:
    MetroTrain("R1", doors=6).stop_at("Park")
    Tram("T4", asked=2).stop_at("Park")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/stops.mjs</code></summary>

```javascript
// Every stop goes the same way. The order is written once. A kind of train is one step, passed in.

function stopAt(station, name, openDoors) {
  console.log(`${name} arrives at ${station}`);
  openDoors(name); // the one step left open
  console.log(`${name} waits 20 seconds`);
  console.log(`${name} closes its doors`);
  console.log(`${name} departs`);
}

const metroTrain = (doors) => (name) =>
  console.log(`${name} opens all ${doors} doors`);

// The door asked for is the one where someone pressed the button.
const tram = (asked) => (name) =>
  console.log(`${name} opens door ${asked} only`);

stopAt('Park', 'R1', metroTrain(6));
stopAt('Park', 'T4', tram(2));
```

</details>

## Use it when

- Several things follow the same steps in the same order, and differ in one or two of them.
- The order matters, and must not be left to each one to remember.

## Skip it when

- One step differs and your language passes functions easily. Pass the step in. No subclass is needed.
- The kinds differ in the order too. Then there is no shared order to keep.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Stops.java
```

```bash
python3 code/stops.py
```

```bash
node code/stops.mjs
```

```text
R1 arrives at Park
R1 opens all 6 doors
R1 waits 20 seconds
R1 closes its doors
R1 departs
T4 arrives at Park
T4 opens door 2 only
T4 waits 20 seconds
T4 closes its doors
T4 departs
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/template-method/page/), or open [`page/index.html`](page/index.html) from a clone.

Two kinds of train made the same stop. Each wrote one step. The order was written once. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
