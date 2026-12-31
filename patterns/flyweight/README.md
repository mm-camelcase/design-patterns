# Flyweight

**Share what is the same, so thousands of objects stay small.**

[Design patterns](../../README.md) · Structural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/flyweight/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=0"><img src="steps/1.png" width="390" alt="20,000 rows. 40,000 objects, 46 different facts."></a></p>

A day's timetable has 20,000 rows. Each names a station and a line. If every row keeps its own copy of both, that is 40,000 objects repeating the same 46 facts.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=3"><img src="steps/4.png" width="390" alt="20,000 rows, 46 objects, where there were 40,000. Row 0, 05:00: points at Red in the pool. Row 6, 05:06: points at Red in the pool. shared: 20000 rows, 46 station and line objects"></a></p>

**Build all the rows again.** The same 20,000 rows, now pointing at 46 shared objects.

<details>
<summary>All six steps</summary>

**1. The problem.** A day's timetable has 20,000 rows. Each names a station and a line. If every row keeps its own copy of both, that is 40,000 objects repeating the same 46 facts.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=0"><img src="steps/1.png" width="390" alt="20,000 rows. 40,000 objects, 46 different facts."></a></p>

**2. Count the plain way.** Build the rows the obvious way, and count. Every row made a station and a line of its own.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=1"><img src="steps/2.png" width="390" alt="20,000 rows, 40,000 objects. Row 0, 05:00: its own S01 and its own Red. Row 6, 05:06: its own S07 and its own Red. plain: 20000 rows, 40000 station and line objects"></a></p>

**3. Keep one of each.** Now rows ask a pool. Row 0 asks for Red, and the pool makes it. Row 6 asks for Red, and is handed the same one.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=2"><img src="steps/3.png" width="390" alt="20,000 rows, 40,000 objects. Row 0, 05:00: points at Red in the pool. Row 6, 05:06: points at Red in the pool. plain: 20000 rows, 40000 station and line objects"></a></p>

**4. Build all the rows again.** The same 20,000 rows, now pointing at 46 shared objects.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=3"><img src="steps/4.png" width="390" alt="20,000 rows, 46 objects, where there were 40,000. Row 0, 05:00: points at Red in the pool. Row 6, 05:06: points at Red in the pool. shared: 20000 rows, 46 station and line objects"></a></p>

**5. A row still reads the same.** Row 6 still says 05:06, S07, Red. It keeps its time for itself and points at the rest.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=4"><img src="steps/5.png" width="390" alt="20,000 rows, 46 objects, where there were 40,000. Row 0, 05:00: points at Red in the pool. Row 6, 05:06: points at Red in the pool. row 6: 05:06 S07 Red"></a></p>

**6. Two rows, one Red.** Rows 0 and 6 hold the very same Red. That is safe only because a line never changes once it is made.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=5"><img src="steps/6.png" width="390" alt="20,000 rows, 46 objects, where there were 40,000. Row 0, 05:00: points at Red in the pool. Row 6, 05:06: points at Red in the pool. rows 0 and 6 share one Red: true"></a></p>

</details>

## How the languages differ

The rows are built the same way in all three. What differs is how much of the pool you write yourself.

- **Java.** A small class with a map for stations and a map for lines. The JDK keeps a pool of its own for small whole numbers: box 127 twice and you hold one object, box 128 twice and you hold two.
- **Python.** Nothing. functools.cache, wrapped around the class that makes a line, is the whole pool.
- **JavaScript.** One short function around a Map. An ordinary object can be changed by any row that holds it, so each shared one is frozen as it is made.

<details>
<summary>Java: <code>code/Rows.java</code></summary>

```java
// A day's 20,000 timetable rows, built twice. First each row makes its own station and line.
// Then the rows ask a pool, which makes each one once and hands it back to every row that asks.

record Station(String name, int platforms) {
    Station(String name) {
        this(name, 2);
    }
}

record Line(String name, int cars) {
    Line(String name) {
        this(name, 8);
    }
}

class Pool {
    private final Map<String, Station> stations = new HashMap<>();
    private final Map<String, Line> lines = new HashMap<>();

    Station station(String name) {
        return stations.computeIfAbsent(name, Station::new);
    }

    Line line(String name) {
        return lines.computeIfAbsent(name, Line::new);
    }
}

record Row(LocalTime time, Station station, Line line) {
    @Override
    public String toString() {
        return time + " " + station.name() + " " + line.name();
    }
}

final List<String> LINES = List.of("Red", "Blue", "Green", "Amber", "Purple", "Grey");

List<Row> build(Function<String, Station> station, Function<String, Line> line) {
    return IntStream.range(0, 20_000).mapToObj(i -> new Row(
            LocalTime.of(5, 0).plusMinutes(i % 1140),
            station.apply("S%02d".formatted(i % 40 + 1)),
            line.apply(LINES.get(i % 6))
    )).toList();
}

// The very same object counts once.
int objects(List<Row> rows) {
    var seen = new IdentityHashMap<Object, Boolean>();
    for (var row : rows) {
        seen.put(row.station(), true);
        seen.put(row.line(), true);
    }
    return seen.size();
}

void main() {
    var plain = build(Station::new, Line::new);
    IO.println("plain: " + plain.size() + " rows, " + objects(plain) + " station and line objects");

    var pool = new Pool();
    var rows = build(pool::station, pool::line);
    IO.println("shared: " + rows.size() + " rows, " + objects(rows) + " station and line objects");

    IO.println("row 6: " + rows.get(6));
    var same = rows.get(0).line() == rows.get(6).line();
    IO.println("rows 0 and 6 share one Red: " + same);
}
```

</details>

<details>
<summary>Python: <code>code/rows.py</code></summary>

```python
"""A day's 20,000 timetable rows, built twice. First each row makes its own station and line.
Then the rows ask a pool, which makes each one once and hands it back to every row that asks."""

from collections.abc import Callable
from functools import cache
from typing import NamedTuple


class Station(NamedTuple):
    name: str
    platforms: int = 2


class Line(NamedTuple):
    name: str
    cars: int = 8


class Row(NamedTuple):
    time: str
    station: Station
    line: Line

    def __str__(self) -> str:
        return f"{self.time} {self.station.name} {self.line.name}"


LINES = ["Red", "Blue", "Green", "Amber", "Purple", "Grey"]


def build(station: Callable[[str], Station], line: Callable[[str], Line]) -> list[Row]:
    return [
        Row(
            time=f"{5 + i % 1140 // 60:02}:{i % 60:02}",
            station=station(f"S{i % 40 + 1:02}"),
            line=line(LINES[i % 6]),
        )
        for i in range(20_000)
    ]


def objects(rows: list[Row]) -> int:
    """The very same object counts once."""
    return len({id(part) for row in rows for part in (row.station, row.line)})


def main() -> None:
    plain = build(Station, Line)
    print(f"plain: {len(plain)} rows, {objects(plain)} station and line objects")

    rows = build(cache(Station), cache(Line))
    print(f"shared: {len(rows)} rows, {objects(rows)} station and line objects")

    print(f"row 6: {rows[6]}")
    same = rows[0].line is rows[6].line
    print(f"rows 0 and 6 share one Red: {str(same).lower()}")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/rows.mjs</code></summary>

```javascript
// A day's 20,000 timetable rows, built twice. First each row makes its own station and line.
// Then the rows ask a pool, which makes each one once and hands it back to every row that asks.

const newStation = name => Object.freeze({ name, platforms: 2 });
const newLine = name => Object.freeze({ name, cars: 8 });

const pooled = make => {
  const made = new Map();
  return name => made.getOrInsertComputed(name, make);
};

const LINES = ['Red', 'Blue', 'Green', 'Amber', 'Purple', 'Grey'];
const two = n => String(n).padStart(2, '0');

const build = (station, line) =>
  Array.from({ length: 20_000 }, (_, i) => ({
    time: `${two(5 + Math.floor(i % 1140 / 60))}:${two(i % 60)}`,
    station: station(`S${two(i % 40 + 1)}`),
    line: line(LINES[i % 6]),
  }));

// The very same object counts once.
const objects = rows => new Set(rows.flatMap(row => [row.station, row.line])).size;

const plain = build(newStation, newLine);
console.log(`plain: ${plain.length} rows, ${objects(plain)} station and line objects`);

const rows = build(pooled(newStation), pooled(newLine));
console.log(`shared: ${rows.length} rows, ${objects(rows)} station and line objects`);

const { time, station, line } = rows[6];
console.log(`row 6: ${time} ${station.name} ${line.name}`);
const same = rows[0].line === rows[6].line;
console.log(`rows 0 and 6 share one Red: ${same}`);
```

</details>

## Use it when

- There are many thousands of objects, and most of what each holds is the same as many others.
- The shared part never changes once it is made.

## Skip it when

- There are a few hundred objects. The pool costs more thought than the memory it saves.
- The shared part can change. One change would then show in every row at once.
- You have not measured that memory is the problem.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Rows.java
```

```bash
python3 code/rows.py
```

```bash
node code/rows.mjs
```

```text
plain: 20000 rows, 40000 station and line objects
shared: 20000 rows, 46 station and line objects
row 6: 05:06 S07 Red
rows 0 and 6 share one Red: true
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/flyweight/page/), or open [`page/index.html`](page/index.html) from a clone.

The same 20,000 rows were built twice. The second time they made 46 stations and lines, not 40,000. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
