# State

**Let an object change what it does when its state changes.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/state/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=0"><img src="steps/1.png" width="390" alt="tap, pass, fault: each checks whether the gate is closed, open, out of order. A new state means a change in every one."></a></p>

A gate acts differently when closed, open or out of order. With a check of the state inside every action, each new state means editing them all, and one missed check lets people through.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=2"><img src="steps/3.png" width="390" alt="What happened: tap. The state open says: already open. The gate still holds the state open. Printed: tap: already open"></a></p>

**Same tap, different state.** The gate is open now, so the same tap goes to a different state. Open answers: already open.

<details>
<summary>All six steps</summary>

**1. The problem.** A gate acts differently when closed, open or out of order. With a check of the state inside every action, each new state means editing them all, and one missed check lets people through.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=0"><img src="steps/1.png" width="390" alt="tap, pass, fault: each checks whether the gate is closed, open, out of order. A new state means a change in every one."></a></p>

**2. Each state knows its own rules.** The gate keeps its current state and hands every tap to it. Closed knows what a tap means for a closed gate: open.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=1"><img src="steps/2.png" width="390" alt="What happened: tap. The state closed says: the gate opens. The gate now holds the state open. Printed: tap: the gate opens"></a></p>

**3. Same tap, different state.** The gate is open now, so the same tap goes to a different state. Open answers: already open.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=2"><img src="steps/3.png" width="390" alt="What happened: tap. The state open says: already open. The gate still holds the state open. Printed: tap: already open"></a></p>

**4. A state names the next one.** Someone walks through. Open says the gate closes, and names closed as the state to hold next.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=3"><img src="steps/4.png" width="390" alt="What happened: pass. The state open says: the gate closes. The gate now holds the state closed. Printed: pass: the gate closes"></a></p>

**5. A state that refuses.** A fault puts the gate out of order. Now the very same tap is turned away: use another gate.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=4"><img src="steps/5.png" width="390" alt="What happened: tap. The state out of order says: use another gate. The gate still holds the state out of order. Printed: tap: use another gate"></a></p>

**6. Back in service.** A repair means something only when the gate is out of order. That state names closed, and the gate is back.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=5"><img src="steps/6.png" width="390" alt="What happened: repair. The state out of order says: the gate is closed. The gate now holds the state closed. Printed: repair: the gate is closed"></a></p>

</details>

## How the languages differ

The gate works the same way in all three. What differs is whether a state is written as code or as data.

- **Java.** Each state is code: one value of an enum, with a method for each of the four actions. That is more to write. In return, leave one action out of one state and the program does not compile.
- **Python.** Each state is data: one entry in a table, saying what to answer and which state comes next. It is shorter, and the rules read at a glance. The cost: leave an answer out and the program still runs, until that action happens in that state, then stops with a KeyError.
- **JavaScript.** The same table as in Python, almost word for word, with the same cost. Here a missing answer stops the program with a TypeError. A table is enough because a rule is only an answer and a next state. If a rule had to work something out, each state would be better as code.

<details>
<summary>Java: <code>code/Gate.java</code></summary>

```java
// A ticket gate keeps one state and hands it everything that happens. The state answers, and names the next.

record Answer(String says, State next) {}

enum State {
    CLOSED {
        Answer tap() { return new Answer("the gate opens", OPEN); }
        Answer pass() { return new Answer("the gate stays closed", CLOSED); }
        Answer fault() { return new Answer("out of order", OUT_OF_ORDER); }
        Answer repair() { return new Answer("nothing to repair", CLOSED); }
    },
    OPEN {
        Answer tap() { return new Answer("already open", OPEN); }
        Answer pass() { return new Answer("the gate closes", CLOSED); }
        Answer fault() { return new Answer("out of order", OUT_OF_ORDER); }
        Answer repair() { return new Answer("nothing to repair", OPEN); }
    },
    OUT_OF_ORDER {
        Answer tap() { return new Answer("use another gate", OUT_OF_ORDER); }
        Answer pass() { return new Answer("the gate stays closed", OUT_OF_ORDER); }
        Answer fault() { return new Answer("out of order", OUT_OF_ORDER); }
        Answer repair() { return new Answer("the gate is closed", CLOSED); }
    };

    abstract Answer tap();
    abstract Answer pass();
    abstract Answer fault();
    abstract Answer repair();
}

class Gate {
    private State state = State.CLOSED;

    void tap() { act("tap", state.tap()); }
    void pass() { act("pass", state.pass()); }
    void fault() { act("fault", state.fault()); }
    void repair() { act("repair", state.repair()); }

    private void act(String event, Answer answer) {
        IO.println(event + ": " + answer.says());
        state = answer.next();
    }
}

void main() {
    var gate = new Gate();
    gate.tap();
    gate.tap();
    gate.pass();
    gate.fault();
    gate.tap();
    gate.repair();
}
```

</details>

<details>
<summary>Python: <code>code/gate.py</code></summary>

```python
"""A ticket gate keeps one state and hands it everything that happens. The state answers, and names the next."""

# For each state: what it answers when something happens, and the state to hold next.
RULES = {
    "closed": {
        "tap": ("the gate opens", "open"),
        "pass": ("the gate stays closed", "closed"),
        "fault": ("out of order", "out of order"),
        "repair": ("nothing to repair", "closed"),
    },
    "open": {
        "tap": ("already open", "open"),
        "pass": ("the gate closes", "closed"),
        "fault": ("out of order", "out of order"),
        "repair": ("nothing to repair", "open"),
    },
    "out of order": {
        "tap": ("use another gate", "out of order"),
        "pass": ("the gate stays closed", "out of order"),
        "fault": ("out of order", "out of order"),
        "repair": ("the gate is closed", "closed"),
    },
}


class Gate:
    def __init__(self) -> None:
        self.state = "closed"

    def handle(self, event: str) -> None:
        says, self.state = RULES[self.state][event]
        print(f"{event}: {says}")


def main() -> None:
    gate = Gate()
    gate.handle("tap")
    gate.handle("tap")
    gate.handle("pass")
    gate.handle("fault")
    gate.handle("tap")
    gate.handle("repair")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/gate.mjs</code></summary>

```javascript
// A ticket gate keeps one state and hands it everything that happens. The state answers, and names the next.

const RULES = {
  closed: {
    tap: { says: 'the gate opens', next: 'open' },
    pass: { says: 'the gate stays closed', next: 'closed' },
    fault: { says: 'out of order', next: 'out of order' },
    repair: { says: 'nothing to repair', next: 'closed' },
  },
  open: {
    tap: { says: 'already open', next: 'open' },
    pass: { says: 'the gate closes', next: 'closed' },
    fault: { says: 'out of order', next: 'out of order' },
    repair: { says: 'nothing to repair', next: 'open' },
  },
  'out of order': {
    tap: { says: 'use another gate', next: 'out of order' },
    pass: { says: 'the gate stays closed', next: 'out of order' },
    fault: { says: 'out of order', next: 'out of order' },
    repair: { says: 'the gate is closed', next: 'closed' },
  },
};

class Gate {
  state = 'closed';

  handle(event) {
    const { says, next } = RULES[this.state][event];
    console.log(`${event}: ${says}`);
    this.state = next;
  }
}

const gate = new Gate();
gate.handle('tap');
gate.handle('tap');
gate.handle('pass');
gate.handle('fault');
gate.handle('tap');
gate.handle('repair');
```

</details>

## Use it when

- What an object does depends on a mode, and there are more than two modes.
- Each mode's rules belong together, and modes will be added.

## Skip it when

- There are two modes and one action. A yes-or-no value and one if are enough.
- The states are only labels, with no behaviour of their own.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Gate.java
```

```bash
python3 code/gate.py
```

```bash
node code/gate.mjs
```

```text
tap: the gate opens
tap: already open
pass: the gate closes
fault: out of order
tap: use another gate
repair: the gate is closed
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/state/page/), or open [`page/index.html`](page/index.html) from a clone.

The same tap did three different things. The gate's own code never asked which state it was in. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
