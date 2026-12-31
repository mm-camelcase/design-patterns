# Prototype

**Make a new object by copying one you have.**

[Design patterns](../../README.md) · Creational pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/prototype/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=0"><img src="steps/1.png" width="390" alt="Weekday: 06:00 Red, 06:10 Blue, 06:20 Red. Saturday is wanted the same, with its first train at 07:30."></a></p>

Saturday's timetable is the weekday one with a later first train. Typing it out again invites mistakes. Better to start from the one we already have.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=4"><img src="steps/5.png" width="390" alt="Weekday: its own rows, 06:00 Red, 06:10 Blue, 06:20 Red. First train 06:00. Saturday: its own rows, 06:00 Red, 06:10 Blue, 06:20 Red."></a></p>

**Copy the rows as well.** Start again. This time the copy gets rows of its own.

<details>
<summary>All six steps</summary>

**1. The problem.** Saturday's timetable is the weekday one with a later first train. Typing it out again invites mistakes. Better to start from the one we already have.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=0"><img src="steps/1.png" width="390" alt="Weekday: 06:00 Red, 06:10 Blue, 06:20 Red. Saturday is wanted the same, with its first train at 07:30."></a></p>

**2. The idea.** Ask the timetable for a copy of itself, then change the copy. Look at where the copy's rows come from.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=1"><img src="steps/2.png" width="390" alt="Weekday: its own rows, 06:00 Red, 06:10 Blue, 06:20 Red. First train 06:00. Saturday: the same rows, 06:00 Red, 06:10 Blue, 06:20 Red."></a></p>

**3. Change the copy.** Saturday's first train moves to 07:30. What does the weekday timetable say now?

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=2"><img src="steps/3.png" width="390" alt="Weekday: its own rows, 07:30 Red, 06:10 Blue, 06:20 Red. First train 06:00. Saturday: the same rows, 07:30 Red, 06:10 Blue, 06:20 Red. First train 07:30."></a></p>

**4. The weekday moved too.** The copy got a new list but the same rows. Both timetables point at one first train.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=3"><img src="steps/4.png" width="390" alt="Weekday: its own rows, 07:30 Red, 06:10 Blue, 06:20 Red. First train 07:30, was 06:00. Saturday: the same rows, 07:30 Red, 06:10 Blue, 06:20 Red. First train 07:30."></a></p>

**5. Copy the rows as well.** Start again. This time the copy gets rows of its own.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=4"><img src="steps/5.png" width="390" alt="Weekday: its own rows, 06:00 Red, 06:10 Blue, 06:20 Red. First train 06:00. Saturday: its own rows, 06:00 Red, 06:10 Blue, 06:20 Red."></a></p>

**6. Change the copy again.** Saturday moves to 07:30. The weekday still says 06:00.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=5"><img src="steps/6.png" width="390" alt="Weekday: its own rows, 06:00 Red, 06:10 Blue, 06:20 Red. First train 06:00. Saturday: its own rows, 07:30 Red, 06:10 Blue, 06:20 Red. First train 07:30."></a></p>

</details>

## How the languages differ

Each language can copy a list in one short call, and that call stops at the list. What differs is who copies the rows.

- **Java.** You do. The row says how to copy itself, and the timetable asks each of its rows for a copy. It is a few more lines, and they show exactly how deep the copy goes.
- **Python.** The standard library does. copy.copy stops at the list, and copy.deepcopy goes on to every row. The timetable is a plain list, with no copying code of its own.
- **JavaScript.** The built-in structuredClone does, but it hands back plain data. These rows are plain objects, so nothing is lost. A row made from a class would come back without its methods.

<details>
<summary>Java: <code>code/Timetables.java</code></summary>

```java
// Saturday's timetable is copied from the weekday one, then changed. How deep did the copy go?

class Row {
    private String time;
    private final String line;

    Row(String time, String line) {
        this.time = time;
        this.line = line;
    }

    Row copy() {
        return new Row(time, line);
    }
}

class Timetable {
    private final List<Row> rows;

    Timetable(List<Row> rows) {
        this.rows = rows;
    }

    Timetable shallowCopy() {
        return new Timetable(new ArrayList<>(rows)); // a new list, the same rows
    }

    Timetable deepCopy() {
        var ownRows = rows.stream().map(Row::copy).toList();
        return new Timetable(ownRows); // a new list, new rows
    }

    String firstTrain() {
        return rows.getFirst().time;
    }

    void moveFirstTrain(String time) {
        rows.getFirst().time = time;
    }
}

Timetable weekdayTimetable() {
    return new Timetable(List.of(
            new Row("06:00", "Red"),
            new Row("06:10", "Blue"),
            new Row("06:20", "Red")));
}

void main() {
    var weekday = weekdayTimetable();
    IO.println("Weekday first train: " + weekday.firstTrain());
    var saturday = weekday.shallowCopy();
    saturday.moveFirstTrain("07:30");
    IO.println("Saturday first train: " + saturday.firstTrain());
    IO.println("Weekday first train: " + weekday.firstTrain());

    weekday = weekdayTimetable(); // start again
    IO.println("Weekday first train: " + weekday.firstTrain());
    saturday = weekday.deepCopy();
    saturday.moveFirstTrain("07:30");
    IO.println("Saturday first train: " + saturday.firstTrain());
    IO.println("Weekday first train: " + weekday.firstTrain());
}
```

</details>

<details>
<summary>Python: <code>code/timetables.py</code></summary>

```python
"""Saturday's timetable is copied from the weekday one, then changed. How deep did the copy go?"""

import copy
from dataclasses import dataclass


@dataclass(slots=True)
class Row:
    time: str
    line: str


type Timetable = list[Row]


def weekday_timetable() -> Timetable:
    return [Row("06:00", "Red"), Row("06:10", "Blue"), Row("06:20", "Red")]


def main() -> None:
    weekday = weekday_timetable()
    print(f"Weekday first train: {weekday[0].time}")
    saturday = copy.copy(weekday)  # a new list, the same rows
    saturday[0].time = "07:30"
    print(f"Saturday first train: {saturday[0].time}")
    print(f"Weekday first train: {weekday[0].time}")

    weekday = weekday_timetable()  # start again
    print(f"Weekday first train: {weekday[0].time}")
    saturday = copy.deepcopy(weekday)  # a new list, new rows
    saturday[0].time = "07:30"
    print(f"Saturday first train: {saturday[0].time}")
    print(f"Weekday first train: {weekday[0].time}")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/timetables.mjs</code></summary>

```javascript
// Saturday's timetable is copied from the weekday one, then changed. How deep did the copy go?

const weekdayTimetable = () => [
  { time: '06:00', line: 'Red' },
  { time: '06:10', line: 'Blue' },
  { time: '06:20', line: 'Red' },
];

let weekday = weekdayTimetable();
console.log(`Weekday first train: ${weekday[0].time}`);
let saturday = [...weekday]; // a new list, the same rows
saturday[0].time = '07:30';
console.log(`Saturday first train: ${saturday[0].time}`);
console.log(`Weekday first train: ${weekday[0].time}`);

weekday = weekdayTimetable(); // start again
console.log(`Weekday first train: ${weekday[0].time}`);
saturday = structuredClone(weekday); // a new list, new rows
saturday[0].time = '07:30';
console.log(`Saturday first train: ${saturday[0].time}`);
console.log(`Weekday first train: ${weekday[0].time}`);
```

</details>

## Use it when

- A new object is mostly the same as one you already have.
- Building one from nothing is slow, or needs facts the code at hand does not have.

## Skip it when

- The parts never change once made. Then sharing them is safe, and a one-level copy is enough.
- The object holds something that must not be doubled, such as an open file or a connection.
- Making a new one is a single short line anyway.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Timetables.java
```

```bash
python3 code/timetables.py
```

```bash
node code/timetables.mjs
```

```text
Weekday first train: 06:00
Saturday first train: 07:30
Weekday first train: 07:30
Weekday first train: 06:00
Saturday first train: 07:30
Weekday first train: 06:00
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/prototype/page/), or open [`page/index.html`](page/index.html) from a clone.

The same change gave two different results. The only difference was how deep the copy went. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
