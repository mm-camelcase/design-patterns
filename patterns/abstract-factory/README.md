# Abstract Factory

**Things that must match are made by one kit. Swap the kit, swap them all.**

[Design patterns](../../README.md) · Creational pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/abstract-factory/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=0"><img src="steps/1.png" width="390" alt="At Mill, the old machine sells a paper ticket. The new reader is a touch reader, and cannot read it. The gate is shut."></a></p>

Mill is changing from paper tickets to cards. The readers were changed and the machine was forgotten. It still sells paper tickets, and the new readers cannot read them.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=2"><img src="steps/3.png" width="390" alt="The set-up of Mill was handed the paper kit. The kit made the ticket: a paper ticket. The kit made the reader: a slot reader. The gate is shut. The gate gets a slot reader"></a></p>

**The pair comes from one place.** The set-up asks the kit twice. The paper kit makes a paper ticket and a slot reader. Which ticket goes with which reader is written once, in the kit.

<details>
<summary>All six steps</summary>

**1. The problem.** Mill is changing from paper tickets to cards. The readers were changed and the machine was forgotten. It still sells paper tickets, and the new readers cannot read them.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=0"><img src="steps/1.png" width="390" alt="At Mill, the old machine sells a paper ticket. The new reader is a touch reader, and cannot read it. The gate is shut."></a></p>

**2. One kit makes both.** Mill's ticketing is set up from a kit. The set-up names no ticket and no reader. It is handed a kit, and will ask it for each part.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=1"><img src="steps/2.png" width="390" alt="The set-up of Mill was handed the paper kit. The ticket has not been made. The reader has not been made. The gate is shut. Mill is set up with the paper kit"></a></p>

**3. The pair comes from one place.** The set-up asks the kit twice. The paper kit makes a paper ticket and a slot reader. Which ticket goes with which reader is written once, in the kit.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=2"><img src="steps/3.png" width="390" alt="The set-up of Mill was handed the paper kit. The kit made the ticket: a paper ticket. The kit made the reader: a slot reader. The gate is shut. The gate gets a slot reader"></a></p>

**4. The set-up works for any kit.** The set-up hands the ticket to the reader, and the gate opens. No line of the set-up says paper, slot, card or touch.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=3"><img src="steps/4.png" width="390" alt="The set-up of Mill was handed the paper kit. The kit made the ticket: a paper ticket. The kit made the reader: a slot reader. The gate is open. The slot reader reads the paper ticket: the gate opens"></a></p>

**5. Swap the kit, swap them all.** Mill changes to cards. One thing changes: the kit handed to the set-up. The ticket and the reader change together.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=4"><img src="steps/5.png" width="390" alt="The set-up of Mill was handed the card kit, in place of the paper kit. The kit made the ticket: a card. The kit made the reader: a touch reader. The gate is shut. The gate gets a touch reader"></a></p>

**6. Nothing was forgotten.** The touch reader reads the card, and the gate opens. Nobody had to remember to change both. Only the kit was changed, and the kit made the rest.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=5"><img src="steps/6.png" width="390" alt="The set-up of Mill was handed the card kit. The kit made the ticket: a card. The kit made the reader: a touch reader. The gate is open. The touch reader reads the card: the gate opens"></a></p>

</details>

## How the languages differ

The set-up is the same in all three. What differs is the shape of a kit. Factory Method leaves one making open. A kit is several makings kept together, so that what they make matches. The pattern puts the pairing in one place, where it is easy to check. It does not stop someone writing a kit whose parts do not match.

- **Java.** The classic form: an interface that lists what a kit makes, and a class for each kit. With the tickets and readers, that is nine types. Java can go further: give the reader and the kit a type parameter, and a kit whose parts do not match does not compile. The price is that both kits, both readers and the set-up must carry it. The JDK uses the pattern itself: a file system makes its own paths, and a path from a zip file cannot be joined to one from the disk.
- **Python.** A class is a value, so a kit is a small dataclass that holds two classes. A kit with a part missing is refused when it is made. A kit whose parts do not match is not refused at all: the gate stays shut. The library uses the pattern too. multiprocessing.get_context() gives a kit that makes processes, locks and queues. A process from the spawn kit refuses a lock from the fork kit.
- **JavaScript.** A kit is a plain object that holds two functions, with no class and no new. It is the shortest of the three, but a part that is missing is noticed only when the set-up asks for it. Node.js uses the pattern too. http and https each make requests, and agents to carry them. A request from one refuses an agent from the other.

<details>
<summary>Java: <code>code/Kits.java</code></summary>

```java
// Mill's ticketing has two parts that must match: the ticket and the reader. One kit makes both.

interface Ticket {
    String name();
}

interface Reader {
    String name();
    boolean reads(Ticket ticket);
}

interface Kit {
    String name();
    Ticket makeTicket();
    Reader makeReader();
}

class PaperTicket implements Ticket {
    public String name() { return "paper ticket"; }
}

class SlotReader implements Reader {
    public String name() { return "slot reader"; }
    public boolean reads(Ticket ticket) { return ticket instanceof PaperTicket; }
}

class PaperKit implements Kit {
    public String name() { return "paper kit"; }
    public Ticket makeTicket() { return new PaperTicket(); }
    public Reader makeReader() { return new SlotReader(); }
}

class Card implements Ticket {
    public String name() { return "card"; }
}

class TouchReader implements Reader {
    public String name() { return "touch reader"; }
    public boolean reads(Ticket ticket) { return ticket instanceof Card; }
}

class CardKit implements Kit {
    public String name() { return "card kit"; }
    public Ticket makeTicket() { return new Card(); }
    public Reader makeReader() { return new TouchReader(); }
}

void setUp(String station, Kit kit) {
    IO.println(station + " is set up with the " + kit.name());
    // Names no kind of ticket or reader. It asks the kit.
    Ticket ticket = kit.makeTicket();
    IO.println("The machine sells a " + ticket.name());
    Reader reader = kit.makeReader();
    IO.println("The gate gets a " + reader.name());
    if (reader.reads(ticket)) {
        IO.println("The " + reader.name() + " reads the " + ticket.name() + ": the gate opens");
    } else {
        IO.println("The " + reader.name() + " cannot read the " + ticket.name() + ": the gate stays shut");
    }
}

void main() {
    setUp("Mill", new PaperKit());
    setUp("Mill", new CardKit());
}
```

</details>

<details>
<summary>Python: <code>code/kits.py</code></summary>

```python
"""Mill's ticketing has two parts that must match: the ticket and the reader. One kit makes both."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol


class Ticket(Protocol):
    name: str


class Reader(Protocol):
    name: str

    def reads(self, ticket: Ticket) -> bool: ...


@dataclass(frozen=True)
class Kit:
    name: str
    make_ticket: Callable[[], Ticket]
    make_reader: Callable[[], Reader]


class PaperTicket:
    name = "paper ticket"


class SlotReader:
    name = "slot reader"

    def reads(self, ticket: Ticket) -> bool:
        return isinstance(ticket, PaperTicket)


# Calling a class makes an object, so a kit is two classes kept together.
PAPER_KIT = Kit("paper kit", make_ticket=PaperTicket, make_reader=SlotReader)


class Card:
    name = "card"


class TouchReader:
    name = "touch reader"

    def reads(self, ticket: Ticket) -> bool:
        return isinstance(ticket, Card)


CARD_KIT = Kit("card kit", make_ticket=Card, make_reader=TouchReader)


def set_up(station: str, kit: Kit) -> None:
    print(f"{station} is set up with the {kit.name}")
    # Names no kind of ticket or reader. It asks the kit.
    ticket = kit.make_ticket()
    print(f"The machine sells a {ticket.name}")
    reader = kit.make_reader()
    print(f"The gate gets a {reader.name}")
    if reader.reads(ticket):
        print(f"The {reader.name} reads the {ticket.name}: the gate opens")
    else:
        print(f"The {reader.name} cannot read the {ticket.name}: the gate stays shut")


def main() -> None:
    set_up("Mill", PAPER_KIT)
    set_up("Mill", CARD_KIT)


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/kits.mjs</code></summary>

```javascript
// Mill's ticketing has two parts that must match: the ticket and the reader. One kit makes both.

const paperTicket = () => ({ name: 'paper ticket', kind: 'paper' });
const slotReader = () => ({
  name: 'slot reader',
  reads: (ticket) => ticket.kind === 'paper',
});
const paperKit = { name: 'paper kit', makeTicket: paperTicket, makeReader: slotReader };

const card = () => ({ name: 'card', kind: 'card' });
const touchReader = () => ({
  name: 'touch reader',
  reads: (ticket) => ticket.kind === 'card',
});
const cardKit = { name: 'card kit', makeTicket: card, makeReader: touchReader };

function setUp(station, kit) {
  console.log(`${station} is set up with the ${kit.name}`);
  // Names no kind of ticket or reader. It asks the kit.
  const ticket = kit.makeTicket();
  console.log(`The machine sells a ${ticket.name}`);
  const reader = kit.makeReader();
  console.log(`The gate gets a ${reader.name}`);
  if (reader.reads(ticket)) {
    console.log(`The ${reader.name} reads the ${ticket.name}: the gate opens`);
  } else {
    console.log(`The ${reader.name} cannot read the ${ticket.name}: the gate stays shut`);
  }
}

setUp('Mill', paperKit);
setUp('Mill', cardKit);
```

</details>

## Use it when

- Two or more things must match each other, and there is more than one matching set.
- A whole set is swapped at once: by place, by customer, or for a test.

## Skip it when

- There is one set. Make the things where you need them.
- Only one thing varies. That is Factory Method, or a value passed in.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Kits.java
```

```bash
python3 code/kits.py
```

```bash
node code/kits.mjs
```

```text
Mill is set up with the paper kit
The machine sells a paper ticket
The gate gets a slot reader
The slot reader reads the paper ticket: the gate opens
Mill is set up with the card kit
The machine sells a card
The gate gets a touch reader
The touch reader reads the card: the gate opens
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/abstract-factory/page/), or open [`page/index.html`](page/index.html) from a clone.

Mill was set up twice by the same routine. Each kit made a ticket and a reader that matched. The routine names no kind of either. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
