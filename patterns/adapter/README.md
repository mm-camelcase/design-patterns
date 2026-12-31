# Adapter

**Make one thing answer to the names another thing expects.**

[Design patterns](../../README.md) · Structural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/adapter/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=0"><img src="steps/1.png" width="390" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it. The bus feed answers with route and seconds. It does not fit the board.  The board is empty."></a></p>

The board can show any feed that answers with a line name and minutes. The bus company's feed answers with a route number and seconds, and its code is not ours to change.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=4"><img src="steps/5.png" width="390" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it. The bus feed answers with route and seconds. The adapter joins it to the board. The bus feed said route 42, seconds 240. The adapter answered line Bus 42, minutes 4. The board has shown Red, 3 min; Bus 42, 4 min."></a></p>

**The board asks, it translates.** The board asks as it always does. The adapter asks the bus feed, turns route 42 and 240 seconds into Bus 42 and 4 minutes, and answers.

<details>
<summary>All six steps</summary>

**1. The problem.** The board can show any feed that answers with a line name and minutes. The bus company's feed answers with a route number and seconds, and its code is not ours to change.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=0"><img src="steps/1.png" width="390" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it. The bus feed answers with route and seconds. It does not fit the board.  The board is empty."></a></p>

**2. A feed that fits.** The train feed already answers in the board's terms. The board asks for the next arrival and shows it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=1"><img src="steps/2.png" width="390" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it.   The board has shown Red, 3 min."></a></p>

**3. A feed that does not.** The bus feed is connected. It has the facts the board wants, under other names and in other units. The board cannot ask it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=2"><img src="steps/3.png" width="390" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it. The bus feed answers with route and seconds. It does not fit the board.  The board has shown Red, 3 min."></a></p>

**4. Put an adapter between them.** The adapter answers the board's question and holds the bus feed behind it. Nothing in the board or in the bus feed changes.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=3"><img src="steps/4.png" width="390" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it. The bus feed answers with route and seconds. The adapter joins it to the board.  The board has shown Red, 3 min."></a></p>

**5. The board asks, it translates.** The board asks as it always does. The adapter asks the bus feed, turns route 42 and 240 seconds into Bus 42 and 4 minutes, and answers.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=4"><img src="steps/5.png" width="390" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it. The bus feed answers with route and seconds. The adapter joins it to the board. The bus feed said route 42, seconds 240. The adapter answered line Bus 42, minutes 4. The board has shown Red, 3 min; Bus 42, 4 min."></a></p>

**6. Every bus, the same way.** 150 seconds becomes 3 minutes. The adapter rounds up, so the board never promises a bus sooner than it comes.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=5"><img src="steps/6.png" width="390" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it. The bus feed answers with route and seconds. The adapter joins it to the board. The bus feed said route 7, seconds 150. The adapter answered line Bus 7, minutes 3. The board has shown Red, 3 min; Bus 42, 4 min; Bus 7, 3 min."></a></p>

</details>

## How the languages differ

The adapter does the same work in all three, in almost the same few lines. What differs is how the board says what it expects, and when a feed that does not fit is noticed.

- **Java.** The board's question is written down first, as an interface. The adapter here is a small record that meets it and holds the bus feed; a lambda would do as well. Hand the board the bus feed itself and the program does not compile.
- **Python.** A feed is anything the board can call, so the adapter is a function that gives back a function. The type hint says what the board expects, but Python does not check it when the program runs. Hand the board the bus feed itself and the program stops when the board asks.
- **JavaScript.** The same shape as Python, with nothing written down about what a feed is. Hand the board the bus feed itself and the program stops when the board asks. Hand it the bus feed's own question and nothing stops: the board shows "undefined: undefined min".

<details>
<summary>Java: <code>code/Board.java</code></summary>

```java
// The departure board shows the next arrival from any feed that answers in its terms.
// The bus company's feed answers in other terms, so an adapter goes between them.

record Arrival(String line, int minutes) {}

interface Feed {
    Arrival nextArrival();
}

class DepartureBoard {
    void show(Feed feed) {
        var next = feed.nextArrival();
        IO.println(next.line() + ": " + next.minutes() + " min");
    }
}

class TrainFeed implements Feed {
    public Arrival nextArrival() {
        return new Arrival("Red", 3);
    }
}

// The bus company's code, not ours to change.
record BusDue(int route, int seconds) {}

class BusFeed {
    private final Queue<BusDue> due = new ArrayDeque<>(
            List.of(new BusDue(42, 240), new BusDue(7, 150)));

    BusDue nextBusDue() {
        return due.remove();
    }
}

// Ours again.
record BusAdapter(BusFeed busFeed) implements Feed {
    public Arrival nextArrival() {
        var bus = busFeed.nextBusDue();
        var minutes = Math.ceilDiv(bus.seconds(), 60); // rounded up
        return new Arrival("Bus " + bus.route(), minutes);
    }
}

void main() {
    var board = new DepartureBoard();
    board.show(new TrainFeed());

    var busFeed = new BusFeed();
    var buses = new BusAdapter(busFeed);
    board.show(buses);
    board.show(buses);
}
```

</details>

<details>
<summary>Python: <code>code/board.py</code></summary>

```python
"""The departure board shows the next arrival from any feed that answers in its terms.

The bus company's feed answers in other terms, so an adapter goes between them.
"""

from collections.abc import Callable
from typing import NamedTuple


class Arrival(NamedTuple):
    line: str
    minutes: int


def show_on_board(next_arrival: Callable[[], Arrival]) -> None:
    arrival = next_arrival()
    print(f"{arrival.line}: {arrival.minutes} min")


def train_feed() -> Arrival:
    return Arrival("Red", 3)


# The bus company's code, not ours to change.
class BusDue(NamedTuple):
    route: int
    seconds: int


class BusFeed:
    def __init__(self) -> None:
        self._due = [BusDue(42, 240), BusDue(7, 150)]

    def next_bus_due(self) -> BusDue:
        return self._due.pop(0)


# Ours again.
def bus_adapter(bus_feed: BusFeed) -> Callable[[], Arrival]:
    def next_arrival() -> Arrival:
        bus = bus_feed.next_bus_due()
        minutes = -(-bus.seconds // 60)  # rounded up
        return Arrival(f"Bus {bus.route}", minutes)

    return next_arrival


def main() -> None:
    show_on_board(train_feed)

    bus_feed = BusFeed()
    buses = bus_adapter(bus_feed)
    show_on_board(buses)
    show_on_board(buses)


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/board.mjs</code></summary>

```javascript
// The departure board shows the next arrival from any feed that answers in its terms.
// The bus company's feed answers in other terms, so an adapter goes between them.

function showOnBoard(nextArrival) {
  const { line, minutes } = nextArrival();
  console.log(`${line}: ${minutes} min`);
}

const trainFeed = () => ({ line: 'Red', minutes: 3 });

// The bus company's code, not ours to change.
class BusFeed {
  #due = [{ route: 42, seconds: 240 }, { route: 7, seconds: 150 }];

  nextBusDue() {
    return this.#due.shift();
  }
}

// Ours again.
const busAdapter = (busFeed) => () => {
  const { route, seconds } = busFeed.nextBusDue();
  const minutes = Math.ceil(seconds / 60); // rounded up
  return { line: `Bus ${route}`, minutes };
};

showOnBoard(trainFeed);

const busFeed = new BusFeed();
const buses = busAdapter(busFeed);
showOnBoard(buses);
showOnBoard(buses);
```

</details>

## Use it when

- You must use code you cannot change, and its names or units do not match yours.
- You want that mismatch handled in one place, not at every call.

## Skip it when

- You can change either side. Then change it.
- The other side lacks a fact you need. An adapter can rename and convert; it cannot invent.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Board.java
```

```bash
python3 code/board.py
```

```bash
node code/board.mjs
```

```text
Red: 3 min
Bus 42: 4 min
Bus 7: 3 min
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/adapter/page/), or open [`page/index.html`](page/index.html) from a clone.

The board showed buses without one line of it changing, and without touching the bus company's code. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
