# Proxy

**Put a stand-in in front of the real thing, with the same face.**

[Design patterns](../../README.md) · Structural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/proxy/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=0"><img src="steps/1.png" width="390" alt="The board is joined straight to the live feed by a slow line. 3 questions wait on it: Park, Park, Park. The feed has been asked 3 times."></a></p>

The live feed is slow, and the board asks it the same question over and over. The board should not have to know that, or change how it asks.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=3"><img src="steps/4.png" width="390" alt="The board, the stand-in and the live feed, in a line. The feed was not reached. The stand-in has kept: Park, Red 3 min. The feed has been asked 1 time. Park: Red in 3 min"></a></p>

**Same question, no trip.** The board asks for Park again. The stand-in answers from memory. The feed is never reached.

<details>
<summary>All six steps</summary>

**1. The problem.** The live feed is slow, and the board asks it the same question over and over. The board should not have to know that, or change how it asks.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=0"><img src="steps/1.png" width="390" alt="The board is joined straight to the live feed by a slow line. 3 questions wait on it: Park, Park, Park. The feed has been asked 3 times."></a></p>

**2. Put a stand-in in front.** The board asks the stand-in exactly as it would ask the feed. The stand-in has no answer yet, so it asks the real feed.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=1"><img src="steps/2.png" width="390" alt="The board, the stand-in and the live feed, in a line. The stand-in has kept: nothing yet. The feed has been asked 1 time. feed asked: Park"></a></p>

**3. It keeps the answer.** The answer goes back to the board. On the way, the stand-in keeps it for next time.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=2"><img src="steps/3.png" width="390" alt="The board, the stand-in and the live feed, in a line. The stand-in has kept: Park, Red 3 min. The feed has been asked 1 time. Park: Red in 3 min"></a></p>

**4. Same question, no trip.** The board asks for Park again. The stand-in answers from memory. The feed is never reached.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=3"><img src="steps/4.png" width="390" alt="The board, the stand-in and the live feed, in a line. The feed was not reached. The stand-in has kept: Park, Red 3 min. The feed has been asked 1 time. Park: Red in 3 min"></a></p>

**5. A new question goes through.** Nobody has asked about Harbour yet. The stand-in passes the question on, and keeps that answer too.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=4"><img src="steps/5.png" width="390" alt="The board, the stand-in and the live feed, in a line. The stand-in has kept: Park, Red 3 min; Harbour, Blue 6 min. The feed has been asked 2 times. Harbour: Blue in 6 min"></a></p>

**6. The board never knew.** Three questions, two trips. The board's code is the same as if it held the feed itself.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=5"><img src="steps/6.png" width="390" alt="The board, the stand-in and the live feed, in a line. The stand-in has kept: Park, Red 3 min; Harbour, Blue 6 min. The feed has been asked 2 times. 3 questions, feed asked 2 times"></a></p>

</details>

## How the languages differ

The stand-in does the same work in all three: look, ask if it must, keep, answer. What differs is how it comes to have the feed's face, and what is built in.

- **Java.** The face is an interface. The feed and the stand-in both sign up to it, and a stand-in that cannot be asked the question does not compile. java.lang.reflect.Proxy can make a stand-in while the program runs, but only for an interface. It refuses a class.
- **Python.** Nothing declares the face. The board calls next_train, and anything that has it will do. functools.cache(feed.next_train) remembers the answers in one line, but it gives back a function, not a feed, and it can forget everything but not just one station. __getattr__ can pass on calls the stand-in does not have, but len() does not go through it.
- **JavaScript.** Nothing declares the face here either, and there is no class: a function makes the stand-in. The built-in Proxy can pass calls on without naming them. But if the real object's class has #private fields, a method that reads one fails when it is called through the stand-in.

<details>
<summary>Java: <code>code/Feed.java</code></summary>

```java
// A board asks a slow feed for the next train, by way of a stand-in that keeps each answer.

record Train(String line, int minutes) {}

interface Feed {
    Train nextTrain(String station);
}

class LiveFeed implements Feed {
    private final Map<String, Train> trains = Map.of(
            "Park", new Train("Red", 3),
            "Harbour", new Train("Blue", 6));
    int asked = 0;

    public Train nextTrain(String station) {
        IO.println("feed asked: " + station);
        asked++; // one more slow trip
        return trains.get(station);
    }
}

class StandIn implements Feed {
    private final Feed feed;
    private final Map<String, Train> memory = new HashMap<>();

    StandIn(Feed feed) {
        this.feed = feed;
    }

    public Train nextTrain(String station) {
        var train = memory.get(station);
        if (train == null) {
            train = feed.nextTrain(station);
            memory.put(station, train);
        }
        return train;
    }
}

class Board {
    private final Feed feed;

    Board(Feed feed) {
        this.feed = feed;
    }

    void show(String station) {
        var train = feed.nextTrain(station);
        IO.println(station + ": " + train.line()
                + " in " + train.minutes() + " min");
    }
}

void main() {
    var live = new LiveFeed();
    var board = new Board(new StandIn(live));
    var questions = List.of("Park", "Park", "Harbour");
    for (var station : questions) {
        board.show(station);
    }
    IO.println(questions.size() + " questions, "
            + "feed asked " + live.asked + " times");
}
```

</details>

<details>
<summary>Python: <code>code/feed.py</code></summary>

```python
"""A board asks a slow feed for the next train, by way of a stand-in that keeps each answer."""

type Train = tuple[str, int]  # the line, and the minutes to wait


class LiveFeed:
    def __init__(self) -> None:
        self.trains = {"Park": ("Red", 3), "Harbour": ("Blue", 6)}
        self.asked = 0

    def next_train(self, station: str) -> Train:
        print(f"feed asked: {station}")
        self.asked += 1  # one more slow trip
        return self.trains[station]


class StandIn:
    def __init__(self, feed) -> None:
        self.feed = feed
        self.memory: dict[str, Train] = {}

    def next_train(self, station: str) -> Train:
        if station not in self.memory:
            self.memory[station] = self.feed.next_train(station)
        return self.memory[station]


def board(feed, station: str) -> None:
    line, minutes = feed.next_train(station)
    print(f"{station}: {line} in {minutes} min")


def main() -> None:
    live = LiveFeed()
    feed = StandIn(live)
    questions = ["Park", "Park", "Harbour"]
    for station in questions:
        board(feed, station)
    print(f"{len(questions)} questions, feed asked {live.asked} times")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/feed.mjs</code></summary>

```javascript
// A board asks a slow feed for the next train, by way of a stand-in that keeps each answer.

const liveFeed = {
  trains: new Map([
    ['Park', { line: 'Red', minutes: 3 }],
    ['Harbour', { line: 'Blue', minutes: 6 }],
  ]),
  asked: 0,
  nextTrain(station) {
    console.log(`feed asked: ${station}`);
    this.asked++; // one more slow trip
    return this.trains.get(station);
  },
};

function standIn(feed) {
  const memory = new Map();
  return {
    nextTrain(station) {
      let train = memory.get(station);
      if (!train) {
        train = feed.nextTrain(station);
        memory.set(station, train);
      }
      return train;
    },
  };
}

function board(feed, station) {
  const { line, minutes } = feed.nextTrain(station);
  console.log(`${station}: ${line} in ${minutes} min`);
}

const feed = standIn(liveFeed);
const questions = ['Park', 'Park', 'Harbour'];
for (const station of questions) {
  board(feed, station);
}
console.log(`${questions.length} questions, feed asked ${liveFeed.asked} times`);
```

</details>

## Use it when

- The real thing is slow, far away or costly, and the code that calls it should not change.
- Each call must be checked, counted or held back before it reaches the real thing.

## Skip it when

- Answers go out of date and you cannot tell when. A kept answer is then a wrong answer.
- Callers need to know whether an answer is fresh.
- The real thing is quick and near. Then the stand-in is only one more thing to go wrong.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Feed.java
```

```bash
python3 code/feed.py
```

```bash
node code/feed.mjs
```

```text
feed asked: Park
Park: Red in 3 min
Park: Red in 3 min
feed asked: Harbour
Harbour: Blue in 6 min
3 questions, feed asked 2 times
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/proxy/page/), or open [`page/index.html`](page/index.html) from a clone.

The board asked three questions in the same way. The feed answered two of them. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
