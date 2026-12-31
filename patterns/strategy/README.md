# Strategy

**The job stays. The rule that does it can be swapped.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/strategy/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=0"><img src="steps/1.png" width="390" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds no rule."></a></p>

Three ways from Park to Harbour. Which is best depends on what you care about: speed, changes or stairs. The planner should not need an "if" for every answer.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=3"><img src="steps/4.png" width="390" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds the rule fewest changes. fewest changes: direct, 19 min"></a></p>

**Swap the rule.** Same planner, same three ways. A different rule picks a different way.

<details>
<summary>All six steps</summary>

**1. The problem.** Three ways from Park to Harbour. Which is best depends on what you care about: speed, changes or stairs. The planner should not need an "if" for every answer.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=0"><img src="steps/1.png" width="390" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds no rule."></a></p>

**2. The idea.** Make each way of choosing a rule of its own. The planner holds one rule and asks it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=1"><img src="steps/2.png" width="390" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds the rule fastest."></a></p>

**3. The planner asks its rule.** The rule looks at the three ways and picks the quickest. The planner only reports what it was told.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=2"><img src="steps/3.png" width="390" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds the rule fastest. fastest: via Central, 14 min"></a></p>

**4. Swap the rule.** Same planner, same three ways. A different rule picks a different way.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=3"><img src="steps/4.png" width="390" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds the rule fewest changes. fewest changes: direct, 19 min"></a></p>

**5. A rule that ignores the clock.** This rule cares about stairs, not minutes. The planner still does not know how the choice is made.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=4"><img src="steps/5.png" width="390" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds the rule step-free. step-free: via Mill, 24 min"></a></p>

**6. A rule written on the spot.** Central is closed today. One new rule, written where it is used. Nothing in the planner changed.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=5"><img src="steps/6.png" width="390" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds the rule not via Central. not via Central: direct, 19 min"></a></p>

</details>

## How the languages differ

The planner is the same in all three. What changes is what a rule has to be before the planner can hold it.

- **Java.** The planner needs a named type for what it holds, so there is a small interface with one method. Each rule is then a short lambda. Before Java 8, each rule had to be a class.
- **Python.** A function is already a value. Each rule is a plain function, and the planner keeps it and calls it. The one line that names Rule is for readers and type checkers. The program runs the same without it.
- **JavaScript.** A function is a value here too, and nothing names its type. Any function that takes the ways and gives one back can be a rule.

<details>
<summary>Java: <code>code/Journey.java</code></summary>

```java
// A planner is asked for the best way from Park to Harbour. The rule it holds decides.

record Way(String name, int minutes, int changes, boolean stepFree) {}

interface Rule {
    Way choose(List<Way> ways);
}

final Rule fastest = ways -> Collections.min(ways, Comparator.comparingInt(Way::minutes));
final Rule fewestChanges = ways -> Collections.min(ways, Comparator.comparingInt(Way::changes));
final Rule stepFree = ways -> ways.stream().filter(Way::stepFree).findFirst().orElseThrow();

class Planner {
    private final List<Way> ways;
    private String label;
    private Rule rule;

    Planner(List<Way> ways) {
        this.ways = List.copyOf(ways);
    }

    void use(String label, Rule rule) {
        this.label = label;
        this.rule = rule;
    }

    void plan() {
        var best = rule.choose(ways);
        IO.println(label + ": " + best.name() + ", " + best.minutes() + " min");
    }
}

void main() {
    var planner = new Planner(List.of(
            new Way("via Central", 14, 1, false),
            new Way("direct", 19, 0, false),
            new Way("via Mill", 24, 1, true)));

    planner.use("fastest", fastest);
    planner.plan();

    planner.use("fewest changes", fewestChanges);
    planner.plan();

    planner.use("step-free", stepFree);
    planner.plan();

    // Central is closed today: one more rule, written where it is used.
    planner.use("not via Central", ways -> ways.stream()
            .filter(way -> !way.name().equals("via Central"))
            .min(Comparator.comparingInt(Way::minutes))
            .orElseThrow());
    planner.plan();
}
```

</details>

<details>
<summary>Python: <code>code/journey.py</code></summary>

```python
"""A planner is asked for the best way from Park to Harbour. The rule it holds decides."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Way:
    name: str
    minutes: int
    changes: int
    step_free: bool


type Rule = Callable[[list[Way]], Way]


def fastest(ways: list[Way]) -> Way:
    return min(ways, key=lambda way: way.minutes)


def fewest_changes(ways: list[Way]) -> Way:
    return min(ways, key=lambda way: way.changes)


def step_free(ways: list[Way]) -> Way:
    return next(way for way in ways if way.step_free)


class Planner:
    label: str
    rule: Rule

    def __init__(self, ways: list[Way]) -> None:
        self.ways = ways

    def use(self, label: str, rule: Rule) -> None:
        self.label = label
        self.rule = rule

    def plan(self) -> None:
        best = self.rule(self.ways)
        print(f"{self.label}: {best.name}, {best.minutes} min")


def main() -> None:
    planner = Planner([
        Way("via Central", minutes=14, changes=1, step_free=False),
        Way("direct", minutes=19, changes=0, step_free=False),
        Way("via Mill", minutes=24, changes=1, step_free=True),
    ])

    planner.use("fastest", fastest)
    planner.plan()

    planner.use("fewest changes", fewest_changes)
    planner.plan()

    planner.use("step-free", step_free)
    planner.plan()

    # Central is closed today: one more rule, written where it is used.
    planner.use("not via Central", lambda ways: min(
        (way for way in ways if way.name != "via Central"),
        key=lambda way: way.minutes,
    ))
    planner.plan()


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/journey.mjs</code></summary>

```javascript
// A planner is asked for the best way from Park to Harbour. The rule it holds decides.

const fastest = (ways) => ways.toSorted((a, b) => a.minutes - b.minutes)[0];
const fewestChanges = (ways) => ways.toSorted((a, b) => a.changes - b.changes)[0];
const stepFree = (ways) => ways.find((way) => way.stepFree);

class Planner {
  constructor(ways) {
    this.ways = ways;
  }

  use(label, rule) {
    this.label = label;
    this.rule = rule;
  }

  plan() {
    const best = this.rule(this.ways);
    console.log(`${this.label}: ${best.name}, ${best.minutes} min`);
  }
}

const planner = new Planner([
  { name: 'via Central', minutes: 14, changes: 1, stepFree: false },
  { name: 'direct', minutes: 19, changes: 0, stepFree: false },
  { name: 'via Mill', minutes: 24, changes: 1, stepFree: true },
]);

planner.use('fastest', fastest);
planner.plan();

planner.use('fewest changes', fewestChanges);
planner.plan();

planner.use('step-free', stepFree);
planner.plan();

// Central is closed today: one more rule, written where it is used.
planner.use('not via Central', (ways) => ways
  .filter((way) => way.name !== 'via Central')
  .toSorted((a, b) => a.minutes - b.minutes)[0]);
planner.plan();
```

</details>

## Use it when

- There are several ways to do one job, and the choice is made while the program runs.
- New ways will keep arriving, and the code that uses them should not have to change.

## Skip it when

- There is one way and no second in sight. Call it directly.
- The ways differ only by a number. Pass the number, not a rule.
- There are two or three fixed choices that will never grow. A plain "if" is easier to read.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Journey.java
```

```bash
python3 code/journey.py
```

```bash
node code/journey.mjs
```

```text
fastest: via Central, 14 min
fewest changes: direct, 19 min
step-free: via Mill, 24 min
not via Central: direct, 19 min
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/strategy/page/), or open [`page/index.html`](page/index.html) from a clone.

The fourth rule was added without touching the planner, in all three languages. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
