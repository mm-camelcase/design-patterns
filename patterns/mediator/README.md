# Mediator

**Let objects talk to one go‑between, not to each other.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/mediator/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=0"><img src="steps/1.png" width="390" alt="R1, B1, R2: every train is joined to every other. 3 trains, 3 links. 4 trains, 6 links."></a></p>

Two trains want one junction. If trains settle it between themselves, every train must know every other train, and each new train means changing all the rest.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=3"><img src="steps/4.png" width="390" alt="R1 is past the junction. B1 is in the junction. The control room: junction B1, waiting nobody. B1 is told: go"></a></p>

**Clear, and pass it on.** R1 reports that it is clear. The control room looks at who is waiting, and tells B1 to go.

<details>
<summary>All six steps</summary>

**1. The problem.** Two trains want one junction. If trains settle it between themselves, every train must know every other train, and each new train means changing all the rest.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=0"><img src="steps/1.png" width="390" alt="R1, B1, R2: every train is joined to every other. 3 trains, 3 links. 4 trains, 6 links."></a></p>

**2. Ask the control room.** R1 asks the control room for the junction. Nobody holds it, so the answer is go.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=1"><img src="steps/2.png" width="390" alt="R1 is in the junction. B1 stands on its own line. The control room: junction R1, waiting nobody. R1 asks for the junction: go"></a></p>

**3. The control room decides.** B1 asks too. The control room knows R1 has the junction, and says wait. B1 does not know that R1 exists.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=2"><img src="steps/3.png" width="390" alt="R1 is in the junction. B1 stands on its own line. The control room: junction R1, waiting B1. B1 asks for the junction: wait"></a></p>

**4. Clear, and pass it on.** R1 reports that it is clear. The control room looks at who is waiting, and tells B1 to go.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=3"><img src="steps/4.png" width="390" alt="R1 is past the junction. B1 is in the junction. The control room: junction B1, waiting nobody. B1 is told: go"></a></p>

**5. B1 goes through.** B1 crosses, and reports clear in its turn. It still knows nothing of R1.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=4"><img src="steps/5.png" width="390" alt="B1 is past the junction. The control room: junction free, waiting nobody. B1 is clear of the junction"></a></p>

**6. A third train.** R2 joins the service knowing one thing: the control room. Not a line of R1 or B1 changed.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=5"><img src="steps/6.png" width="390" alt="B1 is past the junction. R2 is in the junction. The control room: junction R2, waiting nobody. R2 asks for the junction: go"></a></p>

</details>

## How the languages differ

Hardly at all. Each program is the same two classes, almost line for line. The pattern is about who knows whom, and no language settles that for you. Two small things differ: what comes ready-made nearby, and whether a train could read the control room's list.

- **Java.** SubmissionPublisher, in the library, passes each message to every subscriber. It does not choose who may go. The list is private, and between ordinary classes the compiler enforces that. In this short one-file form it does not: a train could read the list.
- **Python.** The underscore marks the list as the control room's own. That is a request, not a barrier: a train could still read it.
- **JavaScript.** An EventEmitter calls every listener. It does not choose who may go. The # on the list is enforced: a file in which a train reads it does not run at all.

<details>
<summary>Java: <code>code/Junction.java</code></summary>

```java
// Two lines meet at one junction. Each train knows the control room, and no other train.

class ControlRoom {
    private final Queue<Train> waiting = new ArrayDeque<>();
    private Train holder; // null while the junction is free

    boolean request(Train train) {
        if (holder == null) {
            holder = train;
            return true;
        }
        waiting.add(train);
        return false;
    }

    void release(Train train) {
        if (train != holder) return;
        holder = null;
        if (!waiting.isEmpty()) {
            holder = waiting.remove();
            holder.go();
        }
    }
}

class Train {
    private final String name;
    private final ControlRoom control;

    Train(String name, ControlRoom control) {
        this.name = name;
        this.control = control;
    }

    void ask() {
        var answer = control.request(this) ? "go" : "wait";
        IO.println(name + " asks for the junction: " + answer);
    }

    void go() {
        IO.println(name + " is told: go");
    }

    void reportClear() {
        IO.println(name + " is clear of the junction");
        control.release(this);
    }
}

void main() {
    var control = new ControlRoom();
    var r1 = new Train("R1", control);
    var b1 = new Train("B1", control);

    r1.ask();
    b1.ask();
    r1.reportClear();
    b1.reportClear();

    var r2 = new Train("R2", control); // a third train
    r2.ask();
}
```

</details>

<details>
<summary>Python: <code>code/junction.py</code></summary>

```python
"""Two lines meet at one junction. Each train knows the control room, and no other train."""

from collections import deque


class ControlRoom:
    def __init__(self) -> None:
        self._waiting: deque[Train] = deque()
        self._holder: Train | None = None  # None while the junction is free

    def request(self, train: Train) -> bool:
        if self._holder is None:
            self._holder = train
            return True
        self._waiting.append(train)
        return False

    def release(self, train: Train) -> None:
        if train is not self._holder:
            return
        self._holder = None
        if self._waiting:
            self._holder = self._waiting.popleft()
            self._holder.go()


class Train:
    def __init__(self, name: str, control: ControlRoom) -> None:
        self._name = name
        self._control = control

    def ask(self) -> None:
        answer = "go" if self._control.request(self) else "wait"
        print(f"{self._name} asks for the junction: {answer}")

    def go(self) -> None:
        print(f"{self._name} is told: go")

    def report_clear(self) -> None:
        print(f"{self._name} is clear of the junction")
        self._control.release(self)


def main() -> None:
    control = ControlRoom()
    r1 = Train("R1", control)
    b1 = Train("B1", control)

    r1.ask()
    b1.ask()
    r1.report_clear()
    b1.report_clear()

    r2 = Train("R2", control)  # a third train
    r2.ask()


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/junction.mjs</code></summary>

```javascript
// Two lines meet at one junction. Each train knows the control room, and no other train.

class ControlRoom {
  #waiting = [];
  #holder = null; // null while the junction is free

  request(train) {
    if (this.#holder === null) {
      this.#holder = train;
      return true;
    }
    this.#waiting.push(train);
    return false;
  }

  release(train) {
    if (train !== this.#holder) return;
    this.#holder = null;
    if (this.#waiting.length > 0) {
      this.#holder = this.#waiting.shift();
      this.#holder.go();
    }
  }
}

class Train {
  #name;
  #control;

  constructor(name, control) {
    this.#name = name;
    this.#control = control;
  }

  ask() {
    const answer = this.#control.request(this) ? 'go' : 'wait';
    console.log(`${this.#name} asks for the junction: ${answer}`);
  }

  go() {
    console.log(`${this.#name} is told: go`);
  }

  reportClear() {
    console.log(`${this.#name} is clear of the junction`);
    this.#control.release(this);
  }
}

const control = new ControlRoom();
const r1 = new Train('R1', control);
const b1 = new Train('B1', control);

r1.ask();
b1.ask();
r1.reportClear();
b1.reportClear();

const r2 = new Train('R2', control); // a third train
r2.ask();
```

</details>

## Use it when

- Several objects affect each other, and the rules between them keep changing.
- You want those rules in one place where they can be read.

## Skip it when

- Two objects talk, and always will. Let them.
- Nobody has to decide anything, only to pass news on. That is Observer.
- The go-between starts doing everyone's work. Then it is the one thing nobody dares change.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Junction.java
```

```bash
python3 code/junction.py
```

```bash
node code/junction.mjs
```

```text
R1 asks for the junction: go
B1 asks for the junction: wait
R1 is clear of the junction
B1 is told: go
B1 is clear of the junction
R2 asks for the junction: go
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/mediator/page/), or open [`page/index.html`](page/index.html) from a clone.

Three trains took one junction in turn. No train held a reference to another. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
