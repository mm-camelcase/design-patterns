# Composite

**Treat one thing and a group of things the same way.**

[Design patterns](../../README.md) · Structural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/composite/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=0"><img src="steps/1.png" width="390" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats. Which am I holding?"></a></p>

A train is units, and a unit is cars. Counting seats means first finding out what you are holding, a car, a unit or a train, and each needs different code.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=3"><img src="steps/4.png" width="390" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats. &quot;seats?&quot; goes to train. train answers 232. unit A answers 136. unit B answers 96. It printed: train: 232 seats"></a></p>

**Ask the whole train.** The train asks its units, and each unit asks its cars. The code that asked wrote one line, the same line as for a single car.

<details>
<summary>All six steps</summary>

**1. The problem.** A train is units, and a unit is cars. Counting seats means first finding out what you are holding, a car, a unit or a train, and each needs different code.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=0"><img src="steps/1.png" width="390" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats. Which am I holding?"></a></p>

**2. Ask one car.** A car knows its own seats. It answers 40.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=1"><img src="steps/2.png" width="390" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats. &quot;seats?&quot; goes to car A1.  It printed: car A1: 40 seats"></a></p>

**3. Ask a unit the same way.** A unit takes the same question. It asks each of its cars and adds up the answers: 136.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=2"><img src="steps/3.png" width="390" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats. &quot;seats?&quot; goes to unit A. unit A answers 136. It printed: unit A: 136 seats"></a></p>

**4. Ask the whole train.** The train asks its units, and each unit asks its cars. The code that asked wrote one line, the same line as for a single car.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=3"><img src="steps/4.png" width="390" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats. &quot;seats?&quot; goes to train. train answers 232. unit A answers 136. unit B answers 96. It printed: train: 232 seats"></a></p>

**5. Add a car.** Car B3 joins unit B. Only unit B is told.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=4"><img src="steps/5.png" width="390" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats; car B3, 40 seats. &quot;add B3&quot; goes to unit B."></a></p>

**6. Nothing else changed.** Ask the train again. The new car is counted, and no code that counts seats was touched.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=5"><img src="steps/6.png" width="390" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats; car B3, 40 seats. &quot;seats?&quot; goes to train. train answers 272. unit A answers 136. unit B answers 136. It printed: train: 272 seats"></a></p>

</details>

## How the languages differ

In all three, the same line asks a car, a unit or a train. What differs is how many types that takes: three in Java, two in Python, none in JavaScript.

- **Java.** An interface promises the answer, a record is a car and a class is a group. Java needs that promise, because it only lets you ask for what a type promises. A closed set of types and one switch would also work. Here each part answers for itself.
- **Python.** Two classes, with no type above them. A car stores its seats and a group works them out, and both are read as part.seats. The hints name both classes, but Python does not check them when it runs.
- **JavaScript.** Cars and groups are plain objects, and one function calls itself on each part. The check for a group is still there, but it is made once, inside that function, and no caller repeats it.

<details>
<summary>Java: <code>code/Seats.java</code></summary>

```java
// How many seats? A car, a unit and a train all take the same question.

interface Part {
    String name();
    int seats();
}

record Car(String name, int seats) implements Part {}

// A unit is a group of cars. A train is a group of units.
class Group implements Part {
    private final String name;
    private final List<Part> parts;

    Group(String name, Part... parts) {
        this.name = name;
        this.parts = new ArrayList<>(List.of(parts));
    }

    public String name() {
        return name;
    }

    public int seats() {
        return parts.stream().mapToInt(Part::seats).sum();
    }

    void add(Part part) {
        parts.add(part);
    }
}

void ask(Part part) {
    IO.println(part.name() + ": " + part.seats() + " seats");
}

void main() {
    var carA1 = new Car("car A1", 40);
    var unitA = new Group("unit A",
            carA1, new Car("car A2", 56), new Car("car A3", 40));
    var unitB = new Group("unit B",
            new Car("car B1", 40), new Car("car B2", 56));
    var train = new Group("train", unitA, unitB);

    ask(carA1);
    ask(unitA);
    ask(train);

    unitB.add(new Car("car B3", 40));
    ask(train);
}
```

</details>

<details>
<summary>Python: <code>code/seats.py</code></summary>

```python
"""How many seats? A car, a unit and a train all take the same question."""

from dataclasses import dataclass


@dataclass
class Car:
    name: str
    seats: int


# A unit is a group of cars. A train is a group of units.
@dataclass
class Group:
    name: str
    parts: list[Car | Group]

    @property
    def seats(self) -> int:
        return sum(part.seats for part in self.parts)


def ask(part: Car | Group) -> None:
    print(f"{part.name}: {part.seats} seats")


def main() -> None:
    car_a1 = Car("car A1", 40)
    unit_a = Group("unit A", [car_a1, Car("car A2", 56), Car("car A3", 40)])
    unit_b = Group("unit B", [Car("car B1", 40), Car("car B2", 56)])
    train = Group("train", [unit_a, unit_b])

    ask(car_a1)
    ask(unit_a)
    ask(train)

    unit_b.parts.append(Car("car B3", 40))
    ask(train)


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/seats.mjs</code></summary>

```javascript
// How many seats? A car, a unit and a train all take the same question.

function seats(part) {
  if (!part.parts) return part.seats; // a car
  return part.parts.reduce((sum, inner) => sum + seats(inner), 0); // a group
}

function ask(part) {
  console.log(`${part.name}: ${seats(part)} seats`);
}

const carA1 = { name: 'car A1', seats: 40 };
const unitA = {
  name: 'unit A',
  parts: [carA1, { name: 'car A2', seats: 56 }, { name: 'car A3', seats: 40 }],
};
const unitB = {
  name: 'unit B',
  parts: [{ name: 'car B1', seats: 40 }, { name: 'car B2', seats: 56 }],
};
const train = { name: 'train', parts: [unitA, unitB] };

ask(carA1);
ask(unitA);
ask(train);

unitB.parts.push({ name: 'car B3', seats: 40 });
ask(train);
```

</details>

## Use it when

- Things contain things of the same kind, to any depth.
- Callers should be able to treat one thing and a group of them alike.

## Skip it when

- There are only ever two fixed levels. Two plain loops are easier to read.
- Single things and groups do not really share a question. Forcing one shape on both gives a car actions that make no sense for it, such as "add a car".

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Seats.java
```

```bash
python3 code/seats.py
```

```bash
node code/seats.mjs
```

```text
car A1: 40 seats
unit A: 136 seats
train: 232 seats
train: 272 seats
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/composite/page/), or open [`page/index.html`](page/index.html) from a clone.

One question was put to a car, a unit and a train. No caller checked which it was asking. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
