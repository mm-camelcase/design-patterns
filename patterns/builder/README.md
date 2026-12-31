# Builder

**Name the parts, check them once, then make the thing.**

[Design patterns](../../README.md) · Creational pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/builder/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=0"><img src="steps/1.png" width="390" alt="park, harbour, none, false, none. park, harbour, mill, true, 09:30. Which is which?"></a></p>

A journey has two parts it must have and three it may. Given as one long list of values, nobody can tell which "true" means what, or what was left out.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=4"><img src="steps/5.png" width="390" alt="Journey 2. from: Park, to: Harbour, via: Mill, step-free: yes, after: 09:30. The check passed. The journey is made, and fixed: Park to Harbour via Mill, step-free, after 09:30."></a></p>

**The same last step.** The same check, the same kind of finished journey, this time with a route through Mill.

<details>
<summary>All six steps</summary>

**1. The problem.** A journey has two parts it must have and three it may. Given as one long list of values, nobody can tell which "true" means what, or what was left out.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=0"><img src="steps/1.png" width="390" alt="park, harbour, none, false, none. park, harbour, mill, true, 09:30. Which is which?"></a></p>

**2. Name each part.** Give the parts one at a time, each by name. Nothing is made yet: the parts are only being collected.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=1"><img src="steps/2.png" width="390" alt="Journey 1. from: Park, to: Harbour, via: none, step-free: no, after: any time. The journey is not made yet."></a></p>

**3. Then ask for the journey.** The last step checks the parts and hands back a finished journey. From here on it cannot be changed.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=2"><img src="steps/3.png" width="390" alt="Journey 1. from: Park, to: Harbour, via: none, step-free: no, after: any time. The check passed. The journey is made, and fixed: Park to Harbour."></a></p>

**4. Add only what you need.** The second journey names three more parts. Any part it leaves out keeps its usual value.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=3"><img src="steps/4.png" width="390" alt="Journey 2. from: Park, to: Harbour, via: Mill, step-free: yes, after: 09:30. The journey is not made yet."></a></p>

**5. The same last step.** The same check, the same kind of finished journey, this time with a route through Mill.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=4"><img src="steps/5.png" width="390" alt="Journey 2. from: Park, to: Harbour, via: Mill, step-free: yes, after: 09:30. The check passed. The journey is made, and fixed: Park to Harbour via Mill, step-free, after 09:30."></a></p>

**6. A journey that makes no sense.** From and to are both Park. The check refuses, so a broken journey never reaches the rest of the program.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=5"><img src="steps/6.png" width="390" alt="Journey 3. from: Park, to: Park, via: none, step-free: no, after: any time. The check refused it: from and to are both Park. No journey was made."></a></p>

</details>

## How the languages differ

The same parts and the same check in all three. What differs is how much you write before a part can be named.

- **Java.** You write the builder. A call cannot name its values, and a parameter cannot have a usual value, so a small class collects the parts, with one method for each. In return, a misspelt part does not compile. The JDK has builders of its own, such as HttpRequest.newBuilder().
- **Python.** You do not need the pattern. One call names the parts, and those left out take their usual values. Python itself refuses a misspelt name, and a call that leaves out from or to.
- **JavaScript.** One object of named options does the job, and the function fills in the usual values. But nothing looks for mistakes: a misspelt stepfree is dropped without a word, and a missing to is only caught because the code checks for it.

<details>
<summary>Java: <code>code/Journeys.java</code></summary>

```java
// A journey is asked for one named part at a time. The last step checks the parts, then makes the journey.

record Journey(String from, String to, String via, boolean stepFree, String after) {
    Journey {
        if (from == null || to == null) throw new IllegalArgumentException("from and to must both be given");
        if (from.equals(to)) throw new IllegalArgumentException("from and to are both " + from);
    }

    @Override
    public String toString() {
        return from + " to " + to
                + (via == null ? "" : " via " + via)
                + (stepFree ? ", step-free" : "")
                + (after == null ? "" : ", after " + after);
    }
}

class JourneyBuilder {
    private String from, to; // must be given
    private String via, after; // none, any time
    private boolean stepFree; // no, unless given

    JourneyBuilder from(String from) { this.from = from; return this; }
    JourneyBuilder to(String to) { this.to = to; return this; }
    JourneyBuilder via(String via) { this.via = via; return this; }
    JourneyBuilder stepFree(boolean stepFree) { this.stepFree = stepFree; return this; }
    JourneyBuilder after(String after) { this.after = after; return this; }

    Journey build() {
        return new Journey(from, to, via, stepFree, after);
    }
}

void main() {
    IO.println(new JourneyBuilder()
            .from("Park")
            .to("Harbour")
            .build());
    IO.println(new JourneyBuilder()
            .from("Park")
            .to("Harbour")
            .via("Mill")
            .stepFree(true)
            .after("09:30")
            .build());
    try {
        IO.println(new JourneyBuilder()
                .from("Park")
                .to("Park")
                .build());
    } catch (IllegalArgumentException refused) {
        IO.println("refused: " + refused.getMessage());
    }
}
```

</details>

<details>
<summary>Python: <code>code/journeys.py</code></summary>

```python
"""A journey is asked for in one call that names its parts. The parts are checked as the journey is made."""

from dataclasses import dataclass


@dataclass(frozen=True, kw_only=True, slots=True)
class Journey:
    from_: str
    to: str
    via: str | None = None
    step_free: bool = False
    after: str | None = None

    def __post_init__(self) -> None:
        if self.from_ == self.to:
            raise ValueError(f"from and to are both {self.to}")

    def __str__(self) -> str:
        via = f" via {self.via}" if self.via is not None else ""
        step_free = ", step-free" if self.step_free else ""
        after = f", after {self.after}" if self.after is not None else ""
        return f"{self.from_} to {self.to}{via}{step_free}{after}"


def main() -> None:
    journey = Journey(from_="Park", to="Harbour")
    print(journey)
    journey = Journey(
        from_="Park",
        to="Harbour",
        via="Mill",
        step_free=True,
        after="09:30",
    )
    print(journey)
    try:
        journey = Journey(from_="Park", to="Park")
        print(journey)
    except ValueError as refused:
        print(f"refused: {refused}")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/journeys.mjs</code></summary>

```javascript
// A journey is asked for in one call, its parts named in one object. The parts are checked, then the journey is made.

function makeJourney({
  from,
  to,
  via = null,
  stepFree = false,
  after = null,
}) {
  if (from == null || to == null) throw new Error('from and to must both be given');
  if (from === to) throw new Error(`from and to are both ${from}`);
  return Object.freeze({ from, to, via, stepFree, after });
}

function describe({ from, to, via, stepFree, after }) {
  return `${from} to ${to}`
    + (via === null ? '' : ` via ${via}`)
    + (stepFree ? ', step-free' : '')
    + (after === null ? '' : `, after ${after}`);
}

console.log(describe(makeJourney({ from: 'Park', to: 'Harbour' })));
console.log(describe(makeJourney({
  from: 'Park',
  to: 'Harbour',
  via: 'Mill',
  stepFree: true,
  after: '09:30',
})));
try {
  console.log(describe(makeJourney({ from: 'Park', to: 'Park' })));
} catch (refused) {
  console.log(`refused: ${refused.message}`);
}
```

</details>

## Use it when

- A thing has many parts, most of them optional, and your language cannot name them in a call.
- The parts arrive a few at a time, from different places, before the thing can be made.

## Skip it when

- There are two or three parts. An ordinary call is clearer.
- Your language names arguments and gives them usual values. Then the call is the builder.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Journeys.java
```

```bash
python3 code/journeys.py
```

```bash
node code/journeys.mjs
```

```text
Park to Harbour
Park to Harbour via Mill, step-free, after 09:30
refused: from and to are both Park
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/builder/page/), or open [`page/index.html`](page/index.html) from a clone.

Three journeys were asked for by naming their parts. Two were made. The one that made no sense was refused, and nothing was handed back. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
