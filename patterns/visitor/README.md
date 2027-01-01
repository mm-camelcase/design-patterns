# Visitor

**Write each job once, outside the things it visits. A new job changes none of them.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/visitor/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=0"><img src="steps/1.png" width="390" alt="Three kinds of part: station, track, junction. Written into each: Inspection, Station list. Asked for now: Track length. One new job, three classes opened."></a></p>

A line has three kinds of part: stations, track and a junction. Each job done on the line, such as an inspection, is written into all three. A new job means opening all three again.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=2"><img src="steps/3.png" width="390" alt="The line: Mill, 2 platforms; track, 2 km; junction; track, 3 km; Harbour, 3 platforms. The job: Inspection. Its rows: station, 2 h a platform; track, 1 h a km; junction, 5 h. At Mill: 4 h. At track: 2 h. At junction: 5 h. Tally: 11 h. Printed: Inspect junction: 5 hours"></a></p>

**The kind picks what is done.** Track next, then the junction. The walk never changes: each part is handed to the job, and the part's kind picks what is done. Two hours, then five.

<details>
<summary>All six steps</summary>

**1. The problem.** A line has three kinds of part: stations, track and a junction. Each job done on the line, such as an inspection, is written into all three. A new job means opening all three again.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=0"><img src="steps/1.png" width="390" alt="Three kinds of part: station, track, junction. Written into each: Inspection, Station list. Asked for now: Track length. One new job, three classes opened."></a></p>

**2. One job, in one place.** Write the inspection once, on its own: what to do at a station, on track and at a junction. Then walk the line. Mill has two platforms: four hours.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=1"><img src="steps/2.png" width="390" alt="The line: Mill, 2 platforms; track, 2 km; junction; track, 3 km; Harbour, 3 platforms. The job: Inspection. Its rows: station, 2 h a platform; track, 1 h a km; junction, 5 h. At Mill: 4 h. Tally: 4 h. Printed: Inspect Mill: 4 hours"></a></p>

**3. The kind picks what is done.** Track next, then the junction. The walk never changes: each part is handed to the job, and the part's kind picks what is done. Two hours, then five.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=2"><img src="steps/3.png" width="390" alt="The line: Mill, 2 platforms; track, 2 km; junction; track, 3 km; Harbour, 3 platforms. The job: Inspection. Its rows: station, 2 h a platform; track, 1 h a km; junction, 5 h. At Mill: 4 h. At track: 2 h. At junction: 5 h. Tally: 11 h. Printed: Inspect junction: 5 hours"></a></p>

**4. The job keeps the tally.** Track again, then Harbour. The tally belongs to the inspection, not to the line: 20 hours. No part kept anything, and no part changed.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=3"><img src="steps/4.png" width="390" alt="The line: Mill, 2 platforms; track, 2 km; junction; track, 3 km; Harbour, 3 platforms. The job: Inspection. Its rows: station, 2 h a platform; track, 1 h a km; junction, 5 h. At Mill: 4 h. At track: 2 h. At junction: 5 h. At track: 3 h. At Harbour: 6 h. Tally: 20 h. Printed: Inspection: 20 hours"></a></p>

**5. Another job, the same line.** A second job walks the same line and does something else. It notes each station's name and passes the track and the junction by.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=4"><img src="steps/5.png" width="390" alt="The line: Mill, 2 platforms; track, 2 km; junction; track, 3 km; Harbour, 3 platforms. The job: Station list. Its rows: station, note its name; track, pass; junction, pass. At Mill: Mill. At track: passed by. At junction: passed by. At track: passed by. At Harbour: Harbour. Tally: Mill, Harbour. Done before: Inspection, 20 h. Printed: Stations: Mill, Harbour"></a></p>

**6. A new job, no part touched.** A third job, written later, adds up the track. No part was opened. The catch: a new kind of part would need a new case in every job.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=5"><img src="steps/6.png" width="390" alt="The line: Mill, 2 platforms; track, 2 km; junction; track, 3 km; Harbour, 3 platforms. No part opened. The job: Track length. Its rows: station, pass; track, add its km; junction, pass. At Mill: passed by. At track: 2 km. At junction: passed by. At track: 3 km. At Harbour: passed by. Tally: 5 km. Done before: Inspection, 20 h. Done before: Station list, Mill, Harbour. Printed: Track: 5 km"></a></p>

</details>

## How the languages differ

Iterator decides the order of the walk. Visitor decides what is done at each stop. Interpreter's tree was answered by one such job, and Visitor is the name for it when the jobs are many and the kinds are settled. What differs here is how the kind picks what is done, and who notices a kind that a job has not learned.

- **Java.** Each job is one switch over the kinds, and the parts are plain records with nothing in them for the jobs. The word sealed says these are all the kinds, so a job with no case for a new one does not compile. The classic form, which you will meet in older code, takes two calls: every part has a method, accept, which calls the job back, and the job has a method for each kind. One call was not enough, because Java picks between methods of the same name when it compiles, and then it knows only that it holds a part. Both forms take 54 lines of code here, but accept puts 4 of them in the parts. The JDK's own Files.walkFileTree hands folders and files to a visitor.
- **Python.** Much the same as the Java: one match over the kinds in each job. The difference is who notices a new kind. On its own, match says nothing when no case fits, so each job ends with a case that refuses, and the first run that meets a depot stops there. Another way is functools.singledispatch: a function is registered for each kind, and a new kind can be registered without opening the job. The library's own visitor, ast.NodeVisitor, finds a method by the kind's name, and passes by any kind it has no method for.
- **JavaScript.** Each part is a plain object that carries its kind as a word, and a job has a method for each kind. The word picks the method, so no switch is needed. To pass a part by, a job says so with an empty method. A job with no method for a new kind fails on the first run that meets one, with the parts before it already done.

<details>
<summary>Java: <code>code/Rounds.java</code></summary>

```java
// Three jobs on one stretch of line: an inspection, a list of its stations, the length of its track.
// Each job is written once, outside the parts. It is handed every part, and the kind picks what is done.

// The kinds of part. None of them knows about any job.
sealed interface Part {}
record Station(String name, int platforms) implements Part {}
record Track(int km) implements Part {}
record Junction() implements Part {}

// A job is handed one part at a time, and keeps its own tally.
interface Job {
    void visit(Part part);
    String result();
}

class Inspection implements Job {
    private int total;

    public void visit(Part part) {
        switch (part) {
            case Station s -> add(s.name(), 2 * s.platforms());
            case Track t -> add("track", t.km());
            case Junction _ -> add("junction", 5);
        }
    }

    private void add(String where, int hours) {
        total += hours;
        IO.println("Inspect " + where + ": " + hours + " hours");
    }

    public String result() { return "Inspection: " + total + " hours"; }
}

class StationList implements Job {
    private final List<String> names = new ArrayList<>();

    public void visit(Part part) {
        switch (part) {
            case Station s -> names.add(s.name());
            case Track _, Junction _ -> {}
        }
    }

    public String result() { return "Stations: " + String.join(", ", names); }
}

// Written later. No part was opened for it.
class TrackLength implements Job {
    private int total;

    public void visit(Part part) {
        switch (part) {
            case Track t -> total += t.km();
            case Station _, Junction _ -> {}
        }
    }

    public String result() { return "Track: " + total + " km"; }
}

void walk(List<Part> line, Job job) {
    for (Part part : line) job.visit(part);
    IO.println(job.result());
}

void main() {
    List<Part> line = List.of(new Station("Mill", 2), new Track(2), new Junction(),
            new Track(3), new Station("Harbour", 3));
    walk(line, new Inspection());
    walk(line, new StationList());
    walk(line, new TrackLength());
}
```

</details>

<details>
<summary>Python: <code>code/rounds.py</code></summary>

```python
"""Three jobs on one stretch of line. Each job is written once, outside the parts, and is handed every part."""

from typing import NamedTuple


# The kinds of part. None of them knows about any job.
class Station(NamedTuple):
    name: str
    platforms: int


class Track(NamedTuple):
    km: int


class Junction(NamedTuple):
    pass


class Inspection:
    def __init__(self):
        self.total = 0

    def visit(self, part):
        match part:
            case Station(name, platforms):
                where, hours = name, 2 * platforms
            case Track(km):
                where, hours = "track", km
            case Junction():
                where, hours = "junction", 5
            case _:
                raise TypeError(f"no case for {part}")
        self.total += hours
        print(f"Inspect {where}: {hours} hours")

    def result(self):
        return f"Inspection: {self.total} hours"


class StationList:
    def __init__(self):
        self.names = []

    def visit(self, part):
        match part:
            case Station(name):
                self.names.append(name)
            case Track() | Junction():
                pass
            case _:
                raise TypeError(f"no case for {part}")

    def result(self):
        return f"Stations: {', '.join(self.names)}"


class TrackLength:  # written later
    def __init__(self):
        self.total = 0

    def visit(self, part):
        match part:
            case Track(km):
                self.total += km
            case Station() | Junction():
                pass
            case _:
                raise TypeError(f"no case for {part}")

    def result(self):
        return f"Track: {self.total} km"


line = [Station("Mill", 2), Track(2), Junction(), Track(3), Station("Harbour", 3)]
for job in Inspection(), StationList(), TrackLength():
    for part in line:
        job.visit(part)
    print(job.result())
```

</details>

<details>
<summary>JavaScript: <code>code/rounds.mjs</code></summary>

```javascript
// Three jobs on one stretch of line: an inspection, a list of its stations, the length of its track.
// Each job is written once, outside the parts. It is handed every part, and the kind picks what is done.

class Inspection {
  #total = 0;

  station({ name, platforms }) { this.#add(name, 2 * platforms); }
  track({ km }) { this.#add('track', km); }
  junction() { this.#add('junction', 5); }

  #add(where, hours) {
    this.#total += hours;
    console.log(`Inspect ${where}: ${hours} hours`);
  }

  result() { return `Inspection: ${this.#total} hours`; }
}

class StationList {
  #names = [];

  station({ name }) { this.#names.push(name); }
  track() {}
  junction() {}

  result() { return `Stations: ${this.#names.join(', ')}`; }
}

// Written later. No part was opened for it.
class TrackLength {
  #total = 0;

  station() {}
  track({ km }) { this.#total += km; }
  junction() {}

  result() { return `Track: ${this.#total} km`; }
}

// A part's kind is a word, and the word is the name of the method that is called.
function walk(line, job) {
  for (const part of line) job[part.kind](part);
  console.log(job.result());
}

// The parts. None of them knows about any job.
const line = [
  { kind: 'station', name: 'Mill', platforms: 2 },
  { kind: 'track', km: 2 },
  { kind: 'junction' },
  { kind: 'track', km: 3 },
  { kind: 'station', name: 'Harbour', platforms: 3 },
];

walk(line, new Inspection());
walk(line, new StationList());
walk(line, new TrackLength());
```

</details>

## Use it when

- The kinds of thing are settled, and the jobs done on them keep growing. Here the third job opened none of the three kinds. With a method on each kind, it opens all three.
- A job should sit in one place, not be spread over every kind.

## Skip it when

- New kinds arrive more often than new jobs. Here a fourth kind, a depot, opens all three jobs. With a method on each kind, it opens none of what is there.
- There are one or two jobs. A method on each kind is simpler. For two jobs it is 30 lines of Java, against 43.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Rounds.java
```

```bash
python3 code/rounds.py
```

```bash
node code/rounds.mjs
```

```text
Inspect Mill: 4 hours
Inspect track: 2 hours
Inspect junction: 5 hours
Inspect track: 3 hours
Inspect Harbour: 6 hours
Inspection: 20 hours
Stations: Mill, Harbour
Track: 5 km
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/visitor/page/), or open [`page/index.html`](page/index.html) from a clone.

Three jobs walked the same five parts, of three kinds. The third job was added without opening a part. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
