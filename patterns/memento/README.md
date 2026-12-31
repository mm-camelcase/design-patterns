# Memento

**Keep a sealed copy of an object's state, to put back later.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/memento/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=0"><img src="steps/1.png" width="390" alt="Service plan: 12 trains an hour, stops Park, Central, Mill, Harbour. The control room has a note of its own: trains, and not all of the rest."></a></p>

A disruption means changing the service plan fast, then putting it back exactly. If the control room notes the old values itself, it must know every detail of the plan, and can miss one.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=4"><img src="steps/5.png" width="390" alt="Service plan: 12 trains an hour, stops Park, Central, Mill, Harbour. The snapshot is open inside the plan. The control room holds nothing. Last printed: plan: 6 trains an hour, stops Park, Central, Harbour"></a></p>

**Hand the snapshot back.** Only the plan opens a snapshot. It reads its old state back out of it.

<details>
<summary>All six steps</summary>

**1. The problem.** A disruption means changing the service plan fast, then putting it back exactly. If the control room notes the old values itself, it must know every detail of the plan, and can miss one.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=0"><img src="steps/1.png" width="390" alt="Service plan: 12 trains an hour, stops Park, Central, Mill, Harbour. The control room has a note of its own: trains, and not all of the rest."></a></p>

**2. Ask the plan for a snapshot.** The plan packs its own state into a snapshot and hands it over. The control room keeps it, and never looks inside.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=1"><img src="steps/2.png" width="390" alt="Service plan: 12 trains an hour, stops Park, Central, Mill, Harbour. The control room holds a sealed snapshot. Last printed: plan: 12 trains an hour, stops Park, Central, Mill, Harbour"></a></p>

**3. Change the plan.** Disruption: six trains an hour, and Mill is skipped. The plan changes twice.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=2"><img src="steps/3.png" width="390" alt="Service plan: 6 trains an hour, stops Park, Central, Harbour. The control room holds a sealed snapshot. Last printed: plan: 12 trains an hour, stops Park, Central, Mill, Harbour"></a></p>

**4. The snapshot did not move.** The live plan is now the disruption plan. The snapshot still holds the old one, with its own copy of the stops.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=3"><img src="steps/4.png" width="390" alt="Service plan: 6 trains an hour, stops Park, Central, Harbour. The control room holds a sealed snapshot. Last printed: plan: 6 trains an hour, stops Park, Central, Harbour"></a></p>

**5. Hand the snapshot back.** Only the plan opens a snapshot. It reads its old state back out of it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=4"><img src="steps/5.png" width="390" alt="Service plan: 12 trains an hour, stops Park, Central, Mill, Harbour. The snapshot is open inside the plan. The control room holds nothing. Last printed: plan: 6 trains an hour, stops Park, Central, Harbour"></a></p>

**6. Exactly as it was.** Twelve trains an hour and Mill is back, in one step. The control room never knew what it was holding.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=5"><img src="steps/6.png" width="390" alt="Service plan: 12 trains an hour, stops Park, Central, Mill, Harbour. The snapshot is open inside the plan. The control room holds nothing. Last printed: plan: 12 trains an hour, stops Park, Central, Mill, Harbour"></a></p>

</details>

## How the languages differ

All three take the same snapshot. What differs is how well each language can keep it shut.

- **Java.** The compiler keeps it shut. The snapshot is a small class inside the plan with every field private, so the control room can hold one but code that reads it does not compile. A record would be shorter, but it prints its contents for whoever holds it.
- **Python.** Good manners keep it shut. The snapshot is a tuple, made in one line, and any code that holds it can read it. What a tuple does give you is that nobody can change it.
- **JavaScript.** A function keeps it shut. The snapshot carries one function, restore, and the old values can be reached only from inside it. The built-in structuredClone does not help: its copy of the plan has lost the private fields and the methods.

<details>
<summary>Java: <code>code/Plan.java</code></summary>

```java
// Disruption: the service plan changes fast, then goes back exactly as it was.
// In between, the control room holds a snapshot of the plan and never reads it.
import java.util.ArrayList;
import java.util.List;

class ControlRoom {
    void main() {
        var plan = new Plan(12, List.of("Park", "Central", "Mill", "Harbour"));
        IO.println(plan);
        var snapshot = plan.save();

        plan.changeTrains(6);
        plan.skip("Mill");
        IO.println(plan);

        plan.restore(snapshot);
        IO.println(plan);
    }
}

class Plan {
    private int trains; // an hour
    private List<String> stops; // in order

    Plan(int trains, List<String> stops) {
        this.trains = trains;
        this.stops = new ArrayList<>(stops);
    }

    void changeTrains(int trains) {
        this.trains = trains;
    }

    void skip(String stop) {
        stops.remove(stop);
    }

    // Only Plan can read what is in here.
    static class Snapshot {
        private final int trains;
        private final List<String> stops;

        private Snapshot(Plan plan) {
            trains = plan.trains;
            stops = List.copyOf(plan.stops);
        }
    }

    Snapshot save() {
        return new Snapshot(this);
    }

    void restore(Snapshot snapshot) {
        trains = snapshot.trains;
        stops = new ArrayList<>(snapshot.stops);
    }

    @Override
    public String toString() {
        return "plan: " + trains + " trains an hour"
                + ", stops " + String.join(", ", stops);
    }
}
```

</details>

<details>
<summary>Python: <code>code/plan.py</code></summary>

```python
"""Disruption: the service plan changes fast, then goes back exactly as it was.

In between, the control room holds a snapshot of the plan and never reads it.
"""

type Snapshot = tuple[int, tuple[str, ...]]


class Plan:
    def __init__(self, trains: int, stops: list[str]) -> None:
        self._trains = trains  # an hour
        self._stops = list(stops)  # in order

    def change_trains(self, trains: int) -> None:
        self._trains = trains

    def skip(self, stop: str) -> None:
        if stop in self._stops:
            self._stops.remove(stop)

    def save(self) -> Snapshot:
        return self._trains, tuple(self._stops)

    def restore(self, snapshot: Snapshot) -> None:
        self._trains, stops = snapshot
        self._stops = list(stops)

    def __str__(self) -> str:
        stops = ", ".join(self._stops)
        return f"plan: {self._trains} trains an hour, stops {stops}"


def control_room() -> None:
    plan = Plan(12, ["Park", "Central", "Mill", "Harbour"])
    print(plan)
    snapshot = plan.save()

    plan.change_trains(6)
    plan.skip("Mill")
    print(plan)

    plan.restore(snapshot)
    print(plan)


if __name__ == "__main__":
    control_room()
```

</details>

<details>
<summary>JavaScript: <code>code/plan.mjs</code></summary>

```javascript
// Disruption: the service plan changes fast, then goes back exactly as it was.
// In between, the control room holds a snapshot of the plan and never reads it.

class Plan {
  #trains; // an hour
  #stops; // in order

  constructor(trains, stops) {
    this.#trains = trains;
    this.#stops = [...stops];
  }

  changeTrains(trains) {
    this.#trains = trains;
  }

  skip(stop) {
    const at = this.#stops.indexOf(stop);
    if (at >= 0) this.#stops.splice(at, 1);
  }

  // The old values live on inside restore. Nothing else can reach them.
  save() {
    const trains = this.#trains;
    const stops = [...this.#stops]; // a copy
    const restore = () => {
      this.#trains = trains;
      this.#stops = [...stops];
    };
    return { restore };
  }

  toString() {
    const stops = this.#stops.join(', ');
    return `plan: ${this.#trains} trains an hour, stops ${stops}`;
  }
}

// The control room
const plan = new Plan(12, ['Park', 'Central', 'Mill', 'Harbour']);
console.log(`${plan}`);
const snapshot = plan.save();

plan.changeTrains(6);
plan.skip('Mill');
console.log(`${plan}`);

snapshot.restore();
console.log(`${plan}`);
```

</details>

## Use it when

- An object must be put back exactly as it was, by code that should not know its insides.
- Reversing each change one by one would be hard to get right.

## Skip it when

- The state is large and saved often. Every snapshot is a full copy.
- The object holds something a copy cannot capture, such as an open connection.
- The state is already plain, public data. Keep a copy and be done.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Plan.java
```

```bash
python3 code/plan.py
```

```bash
node code/plan.mjs
```

```text
plan: 12 trains an hour, stops Park, Central, Mill, Harbour
plan: 6 trains an hour, stops Park, Central, Harbour
plan: 12 trains an hour, stops Park, Central, Mill, Harbour
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/memento/page/), or open [`page/index.html`](page/index.html) from a clone.

The plan changed twice and went back in one step. The control room held the snapshot throughout and never read it. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
