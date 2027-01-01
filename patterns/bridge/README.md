# Bridge

**When a thing varies in two ways, write each way once and join them. Any pair works.**

[Design patterns](../../README.md) · Structural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/bridge/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=0"><img src="steps/1.png" width="390" alt="One class for each pair: single on paper, day pass on a card, single on a card, day pass on paper, single on a phone, day pass on a phone. One phone, two more classes."></a></p>

Two kinds of ticket, each on paper or on a card: four classes. Now tickets go on phones too. That is two more classes, and the single's rule is written a third time.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=4"><img src="steps/5.png" width="390" alt="Kinds: single, one journey; day pass, any number. Joined so far: single to paper, day pass to card, single to card, day pass to paper. In use: ticket 4. Its paper holds 1. The gate opens. A day pass on paper: journey 1, the gate opens"></a></p>

**Any kind on any carrier.** Now cross them: a single on a card, a day pass on paper. No new code was written. Two kinds and two carriers make four tickets.

<details>
<summary>All six steps</summary>

**1. The problem.** Two kinds of ticket, each on paper or on a card: four classes. Now tickets go on phones too. That is two more classes, and the single's rule is written a third time.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=0"><img src="steps/1.png" width="390" alt="One class for each pair: single on paper, day pass on a card, single on a card, day pass on paper, single on a phone, day pass on a phone. One phone, two more classes."></a></p>

**2. Two halves, joined.** Write each kind once and each carrier once. A ticket is a kind that holds a carrier. The single asks its paper for its journeys: none. The paper is stamped, and the gate opens.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=1"><img src="steps/2.png" width="390" alt="Kinds: single, one journey; day pass, any number. Joined so far: single to paper. In use: ticket 1. Its paper holds 1. The gate opens. A single on paper: journey 1, the gate opens"></a></p>

**3. The kind asks its carrier.** The same ticket again. The single asks, and the paper has one stamp. One journey is the single's rule. How a journey is kept is the paper's business.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=2"><img src="steps/3.png" width="390" alt="Kinds: single, one journey; day pass, any number. Joined so far: single to paper. In use: ticket 1. Its paper holds 1. The gate stays shut. A single on paper: used up, the gate stays shut"></a></p>

**4. Another kind, another carrier.** A day pass on a card. Its rule allows any number of journeys, and the card counts them on its chip. Neither knows how the other works.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=3"><img src="steps/4.png" width="390" alt="Kinds: single, one journey; day pass, any number. Joined so far: single to paper, day pass to card. In use: ticket 2. Its card holds 2. The gate opens. A day pass on a card: journey 2, the gate opens"></a></p>

**5. Any kind on any carrier.** Now cross them: a single on a card, a day pass on paper. No new code was written. Two kinds and two carriers make four tickets.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=4"><img src="steps/5.png" width="390" alt="Kinds: single, one journey; day pass, any number. Joined so far: single to paper, day pass to card, single to card, day pass to paper. In use: ticket 4. Its paper holds 1. The gate opens. A day pass on paper: journey 1, the gate opens"></a></p>

**6. One new carrier, no new kind.** Tickets go on phones. One carrier is written, and both kinds work on it at once. The kinds did not change.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=5"><img src="steps/6.png" width="390" alt="Kinds: single, one journey; day pass, any number. Joined so far: single to paper, day pass to card, single to card, day pass to paper, single to phone, day pass to phone. In use: ticket 6. Its phone holds 1. The gate opens. A day pass on a phone: journey 1, the gate opens"></a></p>

</details>

## How the languages differ

In all three a ticket holds a carrier and asks it. What differs is how much has to be named: seven types in Java, four classes in Python, none in JavaScript. In code this looks like Strategy: one object holds another and asks it. The difference is what grows. In Strategy one thing swaps its rule. Here both sides are families, and each grows without the other.

- **Java.** The classic form: an interface for the carrier, an abstract class for the ticket, and a class for each kind. It buys checking: leave the carrier out, or write one that cannot record, and it does not compile. It costs types: six at two kinds by two carriers, where a class for each pair is four, and shorter. The phone makes the pattern the shorter one. Java can be lighter: make each kind a method that hands the ticket its rule, as Python does, and two types go. The JDK uses the pattern in java.util.logging: any handler, which decides where a record goes, takes any formatter, which decides how it is written.
- **Python.** A carrier is a small class, and a kind is a function that is handed one. Nothing declares what a carrier must do, so one that cannot record is noticed only when it is asked to. Kinds written as classes do the same job in a few more lines. The library uses the pattern too: in logging, any handler takes any formatter.
- **JavaScript.** Close to the Python. A kind is a function here too, and a carrier that cannot record is noticed just as late. The difference is the carriers: each is a function that keeps its own record, where Python has a class, and nothing outside can reach what it keeps. Node.js has one half of the pattern: console.Console writes the printing once, and is handed the stream it prints to.

<details>
<summary>Java: <code>code/Tickets.java</code></summary>

```java
// A ticket varies in two ways. Its kind is the rule for using it. Its carrier keeps its journeys.
// Each kind is written once and each carrier is written once. A ticket joins one to the other.

interface Carrier {
    String name();
    int journeys();
    void record();
}

class Paper implements Carrier {
    private String stamps = "";
    public String name() { return "paper"; }
    public int journeys() { return stamps.length(); }
    public void record() { stamps += "|"; }
}

class Card implements Carrier {
    private int chip = 0;
    public String name() { return "a card"; }
    public int journeys() { return chip; }
    public void record() { chip += 1; }
}

class Phone implements Carrier {
    private final List<Instant> app = new ArrayList<>();
    public String name() { return "a phone"; }
    public int journeys() { return app.size(); }
    public void record() { app.add(Instant.now()); }
}

abstract class Ticket {
    private final String name;
    private final Carrier carrier;

    Ticket(String kind, Carrier carrier) {
        this.name = kind + " on " + carrier.name();
        this.carrier = carrier;
    }

    abstract boolean allows(int used);

    void use() {
        if (allows(carrier.journeys())) {
            carrier.record();
            IO.println(name + ": journey " + carrier.journeys() + ", the gate opens");
        } else {
            IO.println(name + ": used up, the gate stays shut");
        }
    }
}

class Single extends Ticket { // one journey
    Single(Carrier carrier) { super("A single", carrier); }
    boolean allows(int used) { return used == 0; }
}

class DayPass extends Ticket { // any number
    DayPass(Carrier carrier) { super("A day pass", carrier); }
    boolean allows(int used) { return true; }
}

void main() {
    Ticket single = new Single(new Paper());
    single.use();
    single.use();
    Ticket dayPass = new DayPass(new Card());
    dayPass.use();
    dayPass.use();
    new Single(new Card()).use();
    new DayPass(new Paper()).use();
    new Single(new Phone()).use();
    new DayPass(new Phone()).use();
}
```

</details>

<details>
<summary>Python: <code>code/tickets.py</code></summary>

```python
"""A ticket varies in two ways. Its kind is the rule for using it. Its carrier keeps its journeys."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Paper:
    stamps: str = ""
    name = "paper"

    def journeys(self) -> int:
        return len(self.stamps)

    def record(self) -> None:
        self.stamps += "|"


@dataclass
class Card:
    chip: int = 0
    name = "a card"

    def journeys(self) -> int:
        return self.chip

    def record(self) -> None:
        self.chip += 1


@dataclass
class Phone:
    app: list[datetime] = field(default_factory=list)
    name = "a phone"

    def journeys(self) -> int:
        return len(self.app)

    def record(self) -> None:
        self.app.append(datetime.now())


class Ticket:
    def __init__(self, kind, carrier, allows) -> None:
        self.name = f"{kind} on {carrier.name}"
        self.carrier = carrier
        self.allows = allows

    def use(self) -> None:
        if self.allows(self.carrier.journeys()):
            self.carrier.record()
            print(f"{self.name}: journey {self.carrier.journeys()}, the gate opens")
        else:
            print(f"{self.name}: used up, the gate stays shut")


def single(carrier) -> Ticket:  # one journey
    return Ticket("A single", carrier, lambda used: used == 0)


def day_pass(carrier) -> Ticket:  # any number
    return Ticket("A day pass", carrier, lambda used: True)


def main() -> None:
    ticket = single(Paper())
    ticket.use()
    ticket.use()
    ticket = day_pass(Card())
    ticket.use()
    ticket.use()
    single(Card()).use()
    day_pass(Paper()).use()
    single(Phone()).use()
    day_pass(Phone()).use()


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/tickets.mjs</code></summary>

```javascript
// A ticket varies in two ways. Its kind is the rule for using it. Its carrier keeps its journeys.
// Each kind is written once and each carrier is written once. A ticket joins one to the other.

function paper() {
  let stamps = '';
  return {
    name: 'paper',
    journeys: () => stamps.length,
    record() { stamps += '|'; },
  };
}

function card() {
  let chip = 0;
  return {
    name: 'a card',
    journeys: () => chip,
    record() { chip += 1; },
  };
}

function phone() {
  const app = [];
  return {
    name: 'a phone',
    journeys: () => app.length,
    record() { app.push(new Date()); },
  };
}

function ticket(kind, carrier, allows) {
  const name = `${kind} on ${carrier.name}`;
  return {
    use() {
      if (allows(carrier.journeys())) {
        carrier.record();
        console.log(`${name}: journey ${carrier.journeys()}, the gate opens`);
      } else {
        console.log(`${name}: used up, the gate stays shut`);
      }
    },
  };
}

const single = (carrier) => // one journey
  ticket('A single', carrier, (used) => used === 0);

const dayPass = (carrier) => // any number
  ticket('A day pass', carrier, () => true);

const first = single(paper());
first.use();
first.use();
const second = dayPass(card());
second.use();
second.use();
single(card()).use();
dayPass(paper()).use();
single(phone()).use();
dayPass(phone()).use();
```

</details>

## Use it when

- A thing varies in two ways, and any choice of one goes with any choice of the other.
- Both sides will grow, and a new one on either side should be one new piece.

## Skip it when

- Only one side varies. Pass that part in: that is Strategy.
- The grid is small and will stay small. In Java, two by two was more code this way, not less.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Tickets.java
```

```bash
python3 code/tickets.py
```

```bash
node code/tickets.mjs
```

```text
A single on paper: journey 1, the gate opens
A single on paper: used up, the gate stays shut
A day pass on a card: journey 1, the gate opens
A day pass on a card: journey 2, the gate opens
A single on a card: journey 1, the gate opens
A day pass on paper: journey 1, the gate opens
A single on a phone: journey 1, the gate opens
A day pass on a phone: journey 1, the gate opens
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/bridge/page/), or open [`page/index.html`](page/index.html) from a clone.

Two kinds and three carriers were written: five pieces. They made six tickets, and the phone changed no kind. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
