# Iterator

**Give out the items one at a time, however they are kept.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/iterator/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=0"><img src="steps/1.png" width="390" alt="Five stations in numbered boxes: 0 Park, 1 Grove, 2 Central, 3 Mill, 4 Harbour. Two callers each keep a counter and reach in by number: 1 and 3. Both break if the way the stations are kept changes."></a></p>

A line keeps its stations somehow: a list today, something else next year. Code that reaches in by position breaks when that changes, and every caller writes the same loop.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=5"><img src="steps/6.png" width="390" alt="The line: Park, express stop; Grove; Central, express stop; Mill; Harbour, express stop. The forwards walker has given Park, Grove. The backwards walker has given Harbour, Mill. Printed: two walkers: Grove and Mill"></a></p>

**Each moves only when asked.** Ask each once more: Grove and Mill. Neither walker has looked any further along the line than that.

<details>
<summary>All six steps</summary>

**1. The problem.** A line keeps its stations somehow: a list today, something else next year. Code that reaches in by position breaks when that changes, and every caller writes the same loop.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=0"><img src="steps/1.png" width="390" alt="Five stations in numbered boxes: 0 Park, 1 Grove, 2 Central, 3 Mill, 4 Harbour. Two callers each keep a counter and reach in by number: 1 and 3. Both break if the way the stations are kept changes."></a></p>

**2. Ask for one at a time.** The line hands over a walker. Each time it is asked, the walker gives the next station. How the stations are kept stays the line's business.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=1"><img src="steps/2.png" width="390" alt="The line: Park, express stop; Grove; Central, express stop; Mill; Harbour, express stop. The forwards walker has given Park. Printed: forwards: Park"></a></p>

**3. Until there are no more.** The loop keeps asking. After Harbour the walker says it has finished, and the loop ends.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=2"><img src="steps/3.png" width="390" alt="The line: Park, express stop; Grove; Central, express stop; Mill; Harbour, express stop. The forwards walker has given Park, Grove, Central, Mill, Harbour and has finished. Printed: forwards: Harbour"></a></p>

**4. A different walk, the same loop.** The express walker passes over Grove and Mill. The loop that uses it has not changed by a letter.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=3"><img src="steps/4.png" width="390" alt="The line: Park, express stop; Grove; Central, express stop; Mill; Harbour, express stop. The express walker has given Park, Central, Harbour and has finished. It passed Grove and Mill. Printed: express: Harbour"></a></p>

**5. Two walkers, one line.** One walker starts from Park, another from Harbour. Each keeps its own place. The line keeps none.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=4"><img src="steps/5.png" width="390" alt="The line: Park, express stop; Grove; Central, express stop; Mill; Harbour, express stop. The forwards walker has given Park. The backwards walker has given Harbour. Printed: two walkers: Park and Harbour"></a></p>

**6. Each moves only when asked.** Ask each once more: Grove and Mill. Neither walker has looked any further along the line than that.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=5"><img src="steps/6.png" width="390" alt="The line: Park, express stop; Grove; Central, express stop; Mill; Harbour, express stop. The forwards walker has given Park, Grove. The backwards walker has given Harbour, Mill. Printed: two walkers: Grove and Mill"></a></p>

</details>

## How the languages differ

All three have this pattern built in: the language's own loop asks a walker for one item at a time. What differs is how you make a walker of your own, and how it says there are no more.

- **Java.** A stream passes over Grove and Mill, and reversed() shows the list backwards. The loop asks a walker two things in turn: is there another, and what is it. By hand, each walker would be a class with a field for its place and a method for each question.
- **Python.** A function with yield is a walker, and it keeps its own place. When there are no more it raises StopIteration, and the loop takes that as the end. By hand, it would be a class with a field for its place, plus __iter__ and __next__.
- **JavaScript.** A function with a star does the same. Each answer carries the station and a done flag. There is no ready-made backwards walker, so this one counts down. By hand, it would be a class with a field for its place, a next method, and Symbol.iterator so that the loop can use it.

<details>
<summary>Java: <code>code/Walks.java</code></summary>

```java
// A line keeps its stations to itself and hands out walkers. Each gives the next station when asked.

record Station(String name, boolean express) {}

class Line implements Iterable<Station> {
    private final List<Station> stations;

    Line(Station... stations) {
        this.stations = List.of(stations);
    }

    public Iterator<Station> iterator() {
        return stations.iterator(); // forwards
    }

    Iterable<Station> express() {
        return () -> stations.stream()
                .filter(Station::express)
                .iterator();
    }

    Iterable<Station> backwards() {
        return stations.reversed();
    }
}

// The one loop. It asks for the next station until there are no more.
void walk(String label, Iterable<Station> stations) {
    for (var station : stations) {
        IO.println(label + ": " + station.name());
    }
}

void main() {
    var line = new Line(
            new Station("Park", true),
            new Station("Grove", false),
            new Station("Central", true),
            new Station("Mill", false),
            new Station("Harbour", true));

    walk("forwards", line);
    walk("express", line.express());

    // Two walkers on one line, each asked by hand.
    var forwards = line.iterator();
    var backwards = line.backwards().iterator();
    IO.println("two walkers: " + forwards.next().name() + " and " + backwards.next().name());
    IO.println("two walkers: " + forwards.next().name() + " and " + backwards.next().name());
}
```

</details>

<details>
<summary>Python: <code>code/walks.py</code></summary>

```python
"""A line keeps its stations to itself and hands out walkers. Each gives the next station when asked."""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Station:
    name: str
    express: bool


class Line:
    def __init__(self, *stations: Station) -> None:
        self._stations = list(stations)

    def __iter__(self) -> Iterator[Station]:
        return iter(self._stations)  # forwards

    def __reversed__(self) -> Iterator[Station]:
        return reversed(self._stations)  # backwards

    def express(self) -> Iterator[Station]:
        for station in self._stations:
            if station.express:
                yield station


# The one loop. It asks for the next station until there are no more.
def walk(label: str, stations: Iterable[Station]) -> None:
    for station in stations:
        print(f"{label}: {station.name}")


def main() -> None:
    line = Line(
        Station("Park", express=True),
        Station("Grove", express=False),
        Station("Central", express=True),
        Station("Mill", express=False),
        Station("Harbour", express=True),
    )

    walk("forwards", line)
    walk("express", line.express())

    # Two walkers on one line, each asked by hand.
    forwards = iter(line)
    backwards = reversed(line)
    print(f"two walkers: {next(forwards).name} and {next(backwards).name}")
    print(f"two walkers: {next(forwards).name} and {next(backwards).name}")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/walks.mjs</code></summary>

```javascript
// A line keeps its stations to itself and hands out walkers. Each gives the next station when asked.

class Line {
  #stations;

  constructor(...stations) {
    this.#stations = stations;
  }

  [Symbol.iterator]() {
    return this.#stations.values(); // forwards
  }

  *express() {
    for (const station of this.#stations) {
      if (station.express) yield station;
    }
  }

  *backwards() {
    for (let i = this.#stations.length - 1; i >= 0; i--) {
      yield this.#stations[i];
    }
  }
}

// The one loop. It asks for the next station until there are no more.
function walk(label, stations) {
  for (const station of stations) {
    console.log(`${label}: ${station.name}`);
  }
}

const line = new Line(
  { name: 'Park', express: true },
  { name: 'Grove', express: false },
  { name: 'Central', express: true },
  { name: 'Mill', express: false },
  { name: 'Harbour', express: true },
);

walk('forwards', line);
walk('express', line.express());

// Two walkers on one line, each asked by hand.
const forwards = Iterator.from(line);
const backwards = line.backwards();
console.log(`two walkers: ${forwards.next().value.name} and ${backwards.next().value.name}`);
console.log(`two walkers: ${forwards.next().value.name} and ${backwards.next().value.name}`);
```

</details>

## Use it when

- Callers need to go through a collection without knowing how it is kept.
- There is more than one useful way to go through it.

## Skip it when

- It is a plain list and will stay one. The language's own loop already is this pattern.
- Callers need to jump straight to the fortieth item. A walker only knows "next".

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Walks.java
```

```bash
python3 code/walks.py
```

```bash
node code/walks.mjs
```

```text
forwards: Park
forwards: Grove
forwards: Central
forwards: Mill
forwards: Harbour
express: Park
express: Central
express: Harbour
two walkers: Park and Harbour
two walkers: Grove and Mill
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/iterator/page/), or open [`page/index.html`](page/index.html) from a clone.

Two different walks ran through the same loop, and a third was asked by hand. Nothing outside the line knew how it keeps its stations. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
