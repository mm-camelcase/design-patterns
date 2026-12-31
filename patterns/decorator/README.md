# Decorator

**Add to what an object does by wrapping it.**

[Design patterns](../../README.md) · Structural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/decorator/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=0"><img src="steps/1.png" width="390" alt="Gate. The fare, from the middle out: single"></a></p>

A single fare is 3.00. Busy times cost more, the airport costs more again, and a railcard halves it. One kind of fare for every mix would mean eight, and each new extra doubles that.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=5"><img src="steps/6.png" width="390" alt="Gate, fare 4.00. The fare, from the middle out: single, gives 3.00; peak +1.00, gives 4.00; railcard half, gives 2.00; airport +2.00, gives 4.00"></a></p>

**Order matters.** The same four parts, with the railcard one place further in. A different price, and no part changed.

<details>
<summary>All six steps</summary>

**1. The problem.** A single fare is 3.00. Busy times cost more, the airport costs more again, and a railcard halves it. One kind of fare for every mix would mean eight, and each new extra doubles that.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=0"><img src="steps/1.png" width="390" alt="Gate. The fare, from the middle out: single"></a></p>

**2. The idea.** Each extra is a wrapper. It holds a fare, and from outside it looks like a fare.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=1"><img src="steps/2.png" width="390" alt="Gate, fare 3.00. The fare, from the middle out: single; peak +1.00"></a></p>

**3. Ask the wrapped fare.** The question goes in to the middle. The answer comes back out, and the wrapper adds its part.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=2"><img src="steps/3.png" width="390" alt="Gate, fare 4.00. The fare, from the middle out: single, gives 3.00; peak +1.00, gives 4.00"></a></p>

**4. Wrap it again.** A wrapper can hold another wrapper. Neither knows what is inside it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=3"><img src="steps/4.png" width="390" alt="Gate, fare 6.00. The fare, from the middle out: single, gives 3.00; peak +1.00, gives 4.00; airport +2.00, gives 6.00"></a></p>

**5. A third wrapper.** The railcard halves whatever comes out of the fare it holds.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=4"><img src="steps/5.png" width="390" alt="Gate, fare 3.00. The fare, from the middle out: single, gives 3.00; peak +1.00, gives 4.00; airport +2.00, gives 6.00; railcard half, gives 3.00"></a></p>

**6. Order matters.** The same four parts, with the railcard one place further in. A different price, and no part changed.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=5"><img src="steps/6.png" width="390" alt="Gate, fare 4.00. The fare, from the middle out: single, gives 3.00; peak +1.00, gives 4.00; railcard half, gives 2.00; airport +2.00, gives 4.00"></a></p>

</details>

## How the languages differ

The idea is the same in all three. What changes is how much you write to say "this is a fare".

- **Java.** The role gets a name, Fare, and each part is a small type of its own. The compiler will not let you wrap anything that is not a fare.
- **Python.** A fare is only asked one thing, so a function is enough. A wrapper takes one function and returns another. The name Fare is a hint for the reader and for checking tools. Python's own decorators, the @ line above a function, are a cousin: they wrap a function once, when it is defined, while these wrap a fare as the program runs.
- **JavaScript.** Functions again, and each part fits on one line. Nothing names the role. Wrap something that is not a fare and you find out only when you ask the price.

<details>
<summary>Java: <code>code/Fares.java</code></summary>

```java
// A gate asks what a journey costs. Each extra wraps a fare, and is a fare too.

interface Fare {
    int price(); // in hundredths, so 300 is 3.00
}

record Single() implements Fare {
    public int price() {
        return 300;
    }
}

record Peak(Fare fare) implements Fare {
    public int price() {
        return fare.price() + 100;
    }
}

record Airport(Fare fare) implements Fare {
    public int price() {
        return fare.price() + 200;
    }
}

record Railcard(Fare fare) implements Fare {
    public int price() {
        return fare.price() / 2;
    }
}

// The gate asks the price and shows it.
void ask(String label, Fare fare) {
    int price = fare.price();
    IO.println("%s: %d.%02d".formatted(label, price / 100, price % 100));
}

void main() {
    Fare fare = new Single();
    ask("single", fare);

    fare = new Peak(fare);
    ask("peak", fare);

    fare = new Airport(fare);
    ask("peak, airport", fare);

    fare = new Railcard(fare);
    ask("peak, airport, railcard", fare);

    // the same parts, with the railcard inside the airport
    fare = new Airport(new Railcard(new Peak(new Single())));
    ask("peak, railcard, airport", fare);
}
```

</details>

<details>
<summary>Python: <code>code/fares.py</code></summary>

```python
"""A gate asks what a journey costs. Each extra wraps a fare, and is a fare too."""

from collections.abc import Callable

# A fare is a function. Call it for the price in hundredths, so 300 is 3.00.
type Fare = Callable[[], int]


def single() -> int:
    return 300


def peak(fare: Fare) -> Fare:
    return lambda: fare() + 100


def airport(fare: Fare) -> Fare:
    return lambda: fare() + 200


def railcard(fare: Fare) -> Fare:
    return lambda: fare() // 2


def ask(label: str, fare: Fare) -> None:
    """The gate asks the price and shows it."""
    print(f"{label}: {fare() / 100:.2f}")


def main() -> None:
    fare: Fare = single
    ask("single", fare)

    fare = peak(fare)
    ask("peak", fare)

    fare = airport(fare)
    ask("peak, airport", fare)

    fare = railcard(fare)
    ask("peak, airport, railcard", fare)

    # the same parts, with the railcard inside the airport
    fare = airport(railcard(peak(single)))
    ask("peak, railcard, airport", fare)


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/fares.mjs</code></summary>

```javascript
// A gate asks what a journey costs. Each extra wraps a fare, and is a fare too.

// A fare is a function. Call it for the price in hundredths, so 300 is 3.00.
const single = () => 300;

// An extra takes a fare and gives back a new one.
const peak = (fare) => () => fare() + 100;
const airport = (fare) => () => fare() + 200;
const railcard = (fare) => () => fare() / 2;

// The gate asks the price and shows it.
function ask(label, fare) {
  console.log(`${label}: ${(fare() / 100).toFixed(2)}`);
}

let fare = single;
ask('single', fare);

fare = peak(fare);
ask('peak', fare);

fare = airport(fare);
ask('peak, airport', fare);

fare = railcard(fare);
ask('peak, airport, railcard', fare);

// the same parts, with the railcard inside the airport
fare = airport(railcard(peak(single)));
ask('peak, railcard, airport', fare);
```

</details>

## Use it when

- Extras can be combined in many ways, and you do not want a new kind of object for every mix.
- You want to add to one object, not to every object of its kind.
- The extras are chosen while the program runs.

## Skip it when

- There is only ever one extra. Put it in the object.
- The order would surprise people. Here the railcard gave 3.00 in one place and 4.00 in another.
- You need to look inside and ask "is there a railcard in here?". A wrapped fare only tells you its price.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Fares.java
```

```bash
python3 code/fares.py
```

```bash
node code/fares.mjs
```

```text
single: 3.00
peak: 4.00
peak, airport: 6.00
peak, airport, railcard: 3.00
peak, railcard, airport: 4.00
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/decorator/page/), or open [`page/index.html`](page/index.html) from a clone.

Four small parts made five different fares here. No mix needed a part of its own. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
