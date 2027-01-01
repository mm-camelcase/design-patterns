# Factory Method

**Shared code asks for a new object. Each kind decides what is made.**

[Design patterns](../../README.md) · Creational pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/factory-method/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=0"><img src="steps/1.png" width="390" alt="The routine has three steps, in order: make, check doors, send out. Its first step names the kind: metro train. The Green line runs trams, and has been given a metro train with 6 doors."></a></p>

Adding a train goes the same way on every line: make it, check its doors, send it out. But the routine names the kind of train itself. So the Green line, which runs trams, gets a metro train.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=2"><img src="steps/3.png" width="390" alt="The routine has three steps, in order: make, check doors, send out. To make a train it asks the line. The Amber line runs metro trains. It made A2, with 6 doors, none checked, now at the depot. The routine holds a train, A2. A2 is a metro train"></a></p>

**The line decides what is made.** Making is the one step each kind of line writes. The Amber line runs metro trains, so it makes one: A2.

<details>
<summary>All six steps</summary>

**1. The problem.** Adding a train goes the same way on every line: make it, check its doors, send it out. But the routine names the kind of train itself. So the Green line, which runs trams, gets a metro train.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=0"><img src="steps/1.png" width="390" alt="The routine has three steps, in order: make, check doors, send out. Its first step names the kind: metro train. The Green line runs trams, and has been given a metro train with 6 doors."></a></p>

**2. The routine asks for a train.** The Amber line needs a train. The routine is written once, for every line. When it reaches the making, it names no kind of train. It asks the line.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=1"><img src="steps/2.png" width="390" alt="The routine has three steps, in order: make, check doors, send out. To make a train it asks the line. The Amber line runs metro trains. Nothing has been made yet. Amber line needs a train"></a></p>

**3. The line decides what is made.** Making is the one step each kind of line writes. The Amber line runs metro trains, so it makes one: A2.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=2"><img src="steps/3.png" width="390" alt="The routine has three steps, in order: make, check doors, send out. To make a train it asks the line. The Amber line runs metro trains. It made A2, with 6 doors, none checked, now at the depot. The routine holds a train, A2. A2 is a metro train"></a></p>

**4. The rest never names a kind.** The routine checks A2's doors and sends it out. It uses only what every train has. No line of it says metro train.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=3"><img src="steps/4.png" width="390" alt="The routine has three steps, in order: make, check doors, send out. To make a train it asks the line. The Amber line runs metro trains. It made A2, with 6 doors, 6 checked, now in service. The routine holds a train, A2. A2 enters service on the Amber line"></a></p>

**5. A new kind of line writes one step.** The Green line runs trams. The making is all it writes. The routine asks it the same way, and this time it gets a tram: T5.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=4"><img src="steps/5.png" width="390" alt="The routine has three steps, in order: make, check doors, send out. To make a train it asks the line. The Green line runs trams. It made T5, with 3 doors, none checked, now at the depot. The routine holds a train, T5. T5 is a tram"></a></p>

**6. The routine did not change.** T5's three doors are checked and it goes out on the Green line. Nobody edited the routine. The new kind of line was added beside it, not inside it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=5"><img src="steps/6.png" width="390" alt="The routine has three steps, in order: make, check doors, send out. To make a train it asks the line. The Green line runs trams. It made T5, with 3 doors, 3 checked, now in service. The routine holds a train, T5. T5 enters service on the Green line"></a></p>

</details>

## How the languages differ

The routine is the same in all three. What differs is how a line brings its making, and when a wrong one is noticed. When each kind writes the making, it is the step left open in Template Method. When the making is passed in, it is a rule passed in, as in Strategy.

- **Java.** The classic form. Each kind of line is a class that writes makeTrain. That costs a class for each kind. In return, a line whose making is missing, or makes no train, does not compile. Java can pass the making in too, as MetroTrain::new. The JDK uses the pattern itself: a for loop asks each collection to make its own iterator.
- **Python.** The making is passed in. A class is a value, and calling it makes an object, so each line is given the class of train it runs. The cost: a line given something that makes no train is not noticed when it is set up, only when the routine runs. The library does this too: defaultdict(list) calls list to make each missing value.
- **JavaScript.** The making is passed in, as a function that returns a new object. It is the shortest of the three, but nothing checks what comes back. The language has the pattern built in: call map() on your own kind of array, and it makes another of that kind.

<details>
<summary>Java: <code>code/Lines.java</code></summary>

```java
// Adding a train goes the same way on every line. Only the making differs, and each kind of line writes it.

interface Train {
    String name();
    String kind();
    int doors();
}

record MetroTrain(String name) implements Train {
    public String kind() { return "a metro train"; }
    public int doors() { return 6; }
}

record Tram(String name) implements Train {
    public String kind() { return "a tram"; }
    public int doors() { return 3; }
}

abstract class Line {
    private final String name;

    Line(String name) {
        this.name = name;
    }

    final void addTrain(String trainName) {
        IO.println(name + " line needs a train");
        // Names no kind of train. It asks the line.
        Train train = makeTrain(trainName);
        IO.println(train.name() + " is " + train.kind());
        IO.println(train.name() + ": " + train.doors() + " doors checked");
        IO.println(train.name() + " enters service on the " + name + " line");
    }

    abstract Train makeTrain(String trainName);
}

class MetroLine extends Line {
    MetroLine(String name) {
        super(name);
    }

    @Override
    Train makeTrain(String trainName) {
        return new MetroTrain(trainName);
    }
}

class TramLine extends Line {
    TramLine(String name) {
        super(name);
    }

    @Override
    Train makeTrain(String trainName) {
        return new Tram(trainName);
    }
}

void main() {
    new MetroLine("Amber").addTrain("A2");
    new TramLine("Green").addTrain("T5");
}
```

</details>

<details>
<summary>Python: <code>code/lines.py</code></summary>

```python
"""Adding a train goes the same way on every line. Only the making differs, and each line is given it."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import ClassVar


@dataclass(frozen=True)
class Train:
    name: str
    kind: ClassVar[str]
    doors: ClassVar[int]


class MetroTrain(Train):
    kind = "a metro train"
    doors = 6


class Tram(Train):
    kind = "a tram"
    doors = 3


@dataclass(frozen=True)
class Line:
    name: str
    make_train: Callable[[str], Train]

    def add_train(self, train_name: str) -> None:
        print(f"{self.name} line needs a train")
        # Names no kind of train. It asks the line.
        train = self.make_train(train_name)
        print(f"{train.name} is {train.kind}")
        print(f"{train.name}: {train.doors} doors checked")
        print(f"{train.name} enters service on the {self.name} line")


def main() -> None:
    # Calling a class makes an object, so the class itself is the making.
    amber = Line("Amber", make_train=MetroTrain)
    green = Line("Green", make_train=Tram)
    amber.add_train("A2")
    green.add_train("T5")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/lines.mjs</code></summary>

```javascript
// Adding a train goes the same way on every line. Only the making differs, and each line brings it.

const metroTrain = (name) => ({ name, kind: 'a metro train', doors: 6 });
const tram = (name) => ({ name, kind: 'a tram', doors: 3 });

const amber = { name: 'Amber', makeTrain: metroTrain };
const green = { name: 'Green', makeTrain: tram };

function addTrain(line, trainName) {
  console.log(`${line.name} line needs a train`);
  // Names no kind of train. It asks the line.
  const train = line.makeTrain(trainName);
  console.log(`${train.name} is ${train.kind}`);
  console.log(`${train.name}: ${train.doors} doors checked`);
  console.log(`${train.name} enters service on the ${line.name} line`);
}

addTrain(amber, 'A2');
addTrain(green, 'T5');
```

</details>

## Use it when

- Shared code needs a new object, and which kind depends on who is asking.
- More kinds will come later, and the shared code should not be edited for each one.

## Skip it when

- There is only one kind. Make it where you need it.
- Only the making differs and your language hands functions or classes around easily. Pass the making in. No subclass is needed.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Lines.java
```

```bash
python3 code/lines.py
```

```bash
node code/lines.mjs
```

```text
Amber line needs a train
A2 is a metro train
A2: 6 doors checked
A2 enters service on the Amber line
Green line needs a train
T5 is a tram
T5: 3 doors checked
T5 enters service on the Green line
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/factory-method/page/), or open [`page/index.html`](page/index.html) from a clone.

Two kinds of line added a train. Each wrote the making. The routine was written once and names no kind of train. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
