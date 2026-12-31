# Singleton

**Make sure there is only one, and hand everyone that one.**

[Design patterns](../../README.md) · Creational pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/singleton/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=0"><img src="steps/1.png" width="390" alt="Park board: its own clock says 08:02. Harbour board: its own clock says 08:05. The boards disagree."></a></p>

Every board shows the time. If each board keeps a clock of its own, the clocks drift apart, and a train is on time at Park and late at Harbour.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=4"><img src="steps/5.png" width="390" alt="One network clock: 08:05. Park board: holds the clock, last read 08:05. Harbour board: holds the clock, last read 08:05."></a></p>

**Seen everywhere.** Both boards read again. Neither was told anything. They are reading the same clock.

<details>
<summary>All six steps</summary>

**1. The problem.** Every board shows the time. If each board keeps a clock of its own, the clocks drift apart, and a train is on time at Park and late at Harbour.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=0"><img src="steps/1.png" width="390" alt="Park board: its own clock says 08:02. Harbour board: its own clock says 08:05. The boards disagree."></a></p>

**2. One clock, one way to reach it.** There is one clock for the whole network, and one place to ask for it. Park's board asks, and reads 08:00.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=1"><img src="steps/2.png" width="390" alt="One network clock: 08:00. Park board: holds the clock, last read 08:00. Harbour board: has not asked yet."></a></p>

**3. Ask again, get the same one.** Harbour's board asks too. No second clock is made: it is handed the one Park's board already has.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=2"><img src="steps/3.png" width="390" alt="One network clock: 08:00. Park board: holds the clock, last read 08:00. Harbour board: holds the clock, last read 08:00."></a></p>

**4. One change.** The control room moves the clock on five minutes. It is changing the only clock there is.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=3"><img src="steps/4.png" width="390" alt="One network clock: 08:05. Park board: holds the clock, last read 08:00. Harbour board: holds the clock, last read 08:00. The control room moved it on 5 minutes."></a></p>

**5. Seen everywhere.** Both boards read again. Neither was told anything. They are reading the same clock.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=4"><img src="steps/5.png" width="390" alt="One network clock: 08:05. Park board: holds the clock, last read 08:05. Harbour board: holds the clock, last read 08:05."></a></p>

**6. One object, for good and ill.** What the two boards hold is one object. That is the point, and the risk: any code, anywhere, can reach it and change it.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=5"><img src="steps/6.png" width="390" alt="One network clock: 08:05. Park board: holds the clock, last read 08:05. Harbour board: holds the clock, last read 08:05. Both boards hold one object."></a></p>

</details>

## How the languages differ

The three programs are almost the same. What differs is who makes sure there is only one clock, and when that clock is made.

- **Java.** The language makes sure. Java itself makes the one value of the enum, the first time anything asks for it. Code that tries to make a second one does not compile.
- **Python.** The file makes sure. It runs once, however many others import it, so the clock is made as the file loads, before anyone asks. This is a habit, not a rule: nothing stops a second NetworkClock().
- **JavaScript.** The file makes sure here too, and the clock is a plain object with no class to make another from. One catch: import the same file by a different address, such as with ?copy=2 after its name, and it runs again and gives a second clock.

<details>
<summary>Java: <code>code/NetworkClock.java</code></summary>

```java
// Every board must show the same time, so the network has one clock. Whoever asks is handed that one.

enum NetworkClock {
    INSTANCE; // the only one

    private LocalTime now = LocalTime.of(8, 0);

    String time() {
        return now.toString();
    }

    void moveOn(int minutes) {
        now = now.plusMinutes(minutes);
    }
}

class Board {
    final String place;
    final NetworkClock clock;

    Board(String place) {
        this.place = place;
        this.clock = NetworkClock.INSTANCE;
    }

    void show() {
        IO.println(place + " board: " + clock.time());
    }
}

// Nobody hands the control room the clock. It asks for it, as the boards do.
void controlRoomMovesOn(int minutes) {
    NetworkClock.INSTANCE.moveOn(minutes);
}

void main() {
    var park = new Board("Park");
    park.show();
    var harbour = new Board("Harbour");
    harbour.show();

    controlRoomMovesOn(5);
    park.show();
    harbour.show();

    var same = park.clock == harbour.clock;
    IO.println("same clock: " + same);
}
```

</details>

<details>
<summary>Python: <code>code/network_clock.py</code></summary>

```python
"""Every board must show the same time, so the network has one clock. Whoever asks is handed that one."""

DAY = 24 * 60


class NetworkClock:
    def __init__(self) -> None:
        self.minutes = 8 * 60  # it starts at 08:00

    def time(self) -> str:
        hours, minutes = divmod(self.minutes, 60)
        return f"{hours:02}:{minutes:02}"

    def move_on(self, minutes: int) -> None:
        self.minutes = (self.minutes + minutes) % DAY


network_clock = NetworkClock()  # the only one


class Board:
    def __init__(self, place: str) -> None:
        self.place = place
        self.clock = network_clock

    def show(self) -> None:
        print(f"{self.place} board: {self.clock.time()}")


# Nobody hands the control room the clock. It asks for it, as the boards do.
def control_room_moves_on(minutes: int) -> None:
    network_clock.move_on(minutes)


def main() -> None:
    park = Board("Park")
    park.show()
    harbour = Board("Harbour")
    harbour.show()

    control_room_moves_on(5)
    park.show()
    harbour.show()

    same = park.clock is harbour.clock
    print(f"same clock: {str(same).lower()}")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/network_clock.mjs</code></summary>

```javascript
// Every board must show the same time, so the network has one clock. Whoever asks is handed that one.

const networkClock = { // the only one
  now: Temporal.PlainTime.from('08:00'),

  time() {
    return this.now.toString({ smallestUnit: 'minute' });
  },

  moveOn(minutes) {
    this.now = this.now.add({ minutes });
  },
};

class Board {
  constructor(place) {
    this.place = place;
    this.clock = networkClock;
  }

  show() {
    console.log(`${this.place} board: ${this.clock.time()}`);
  }
}

// Nobody hands the control room the clock. It asks for it, as the boards do.
function controlRoomMovesOn(minutes) {
  networkClock.moveOn(minutes);
}

const park = new Board('Park');
park.show();
const harbour = new Board('Harbour');
harbour.show();

controlRoomMovesOn(5);
park.show();
harbour.show();

const same = park.clock === harbour.clock;
console.log(`same clock: ${same}`);
```

</details>

## Use it when

- There must be exactly one of something, and everything must agree with it.
- Making a second one would be wrong, not just wasteful.

## Skip it when

- You only want something that is easy to reach from anywhere. Pass it to the code that needs it.
- Tests need a fresh one each time, or two with different settings.
- Many parts of the program change it. Then a wrong value has no obvious cause.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/NetworkClock.java
```

```bash
python3 code/network_clock.py
```

```bash
node code/network_clock.mjs
```

```text
Park board: 08:00
Harbour board: 08:00
Park board: 08:05
Harbour board: 08:05
same clock: true
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/singleton/page/), or open [`page/index.html`](page/index.html) from a clone.

Two boards asked at different times and were handed the same clock. One change showed on both. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
