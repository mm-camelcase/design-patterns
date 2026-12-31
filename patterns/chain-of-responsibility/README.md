# Chain of Responsibility

**Pass a question along a line until one of them answers.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=0"><img src="steps/1.png" width="390" alt="One function holds every rule, one inside the next: Child, Off-peak, Standard. A new rule has to be cut into the middle."></a></p>

One fare, several rules: child, off-peak, standard. As one long if and else, every new rule means opening the same code again, and the order hides in the nesting.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=2"><img src="steps/3.png" width="390" alt="The question is child, off-peak. The rules in line: Child, Off-peak, Standard. Child answers 1.50. Never asked: Off-peak, Standard."></a></p>

**The first that can, answers.** A child, off-peak. The child rule answers 1.50, and the question stops there. Off-peak is never asked.

<details>
<summary>All six steps</summary>

**1. The problem.** One fare, several rules: child, off-peak, standard. As one long if and else, every new rule means opening the same code again, and the order hides in the nesting.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=0"><img src="steps/1.png" width="390" alt="One function holds every rule, one inside the next: Child, Off-peak, Standard. A new rule has to be cut into the middle."></a></p>

**2. A line of rules.** The question goes to the first rule. Child says "not mine" and passes it on. So does off-peak. Standard always answers: 3.00.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=1"><img src="steps/2.png" width="390" alt="The question is adult, peak. The rules in line: Child, Off-peak, Standard. Passed: Child, Off-peak. Standard answers 3.00."></a></p>

**3. The first that can, answers.** A child, off-peak. The child rule answers 1.50, and the question stops there. Off-peak is never asked.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=2"><img src="steps/3.png" width="390" alt="The question is child, off-peak. The rules in line: Child, Off-peak, Standard. Child answers 1.50. Never asked: Off-peak, Standard."></a></p>

**4. Order is part of the rules.** An adult, off-peak, passes child and stops at off-peak: 2.00. The child a moment ago never got that far.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=3"><img src="steps/4.png" width="390" alt="The question is adult, off-peak. The rules in line: Child, Off-peak, Standard. Passed: Child. Off-peak answers 2.00. Never asked: Standard."></a></p>

**5. Add a rule.** A senior rule goes into the line after child. No other rule changes, and nor does the code that asks.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=4"><img src="steps/5.png" width="390" alt="The line of rules is now Child, Senior, Off-peak, Standard. Senior is new."></a></p>

**6. The new rule answers.** A senior at peak time passes child and stops at senior: 1.00. Before, this question went all the way to standard.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=5"><img src="steps/6.png" width="390" alt="The question is senior, peak. The rules in line: Child, Senior, Off-peak, Standard. Passed: Child. Senior answers 1.00. Never asked: Off-peak, Standard."></a></p>

</details>

## How the languages differ

The three come out much alike: a list of small functions, and a few lines that stop at the first answer. The textbook form makes each rule an object that holds the next one. That adds a class for every rule, and each rule has to pass the question on itself.

- **Java.** A rule gives back an Optional, and an empty one means "not mine". The rules go through a stream, and findFirst stops it at the first answer.
- **Python.** None means "not mine". A generator asks the next rule only when next() wants another reply. Python finds its own modules this way: it asks the finders in sys.meta_path in order, until one does not say None.
- **JavaScript.** null means "not mine". The call to values() matters: without it, map would ask every rule before find looked at any reply. There is another style here, where each rule is handed the next one to call. Node.js uses it for its own module hooks.

<details>
<summary>Java: <code>code/FareRules.java</code></summary>

```java
// What does a passenger pay? The rules stand in a line, and the first one that can, answers.

record Question(String passenger, String time) {}

record Answer(String rule, int pence) {}

interface Rule {
    Optional<Answer> answer(Question q); // empty means "not mine"
}

Rule child = q -> q.passenger().equals("child")
        ? Optional.of(new Answer("child", 150))
        : Optional.empty();
Rule offPeak = q -> q.time().equals("off-peak")
        ? Optional.of(new Answer("off-peak", 200))
        : Optional.empty();
Rule standard = q -> Optional.of(new Answer("standard", 300));

// The code that asks. It does not know which rule will answer.
void ask(List<Rule> line, Question q) {
    var answer = line.stream()
            .flatMap(rule -> rule.answer(q).stream())
            .findFirst().orElseThrow();
    IO.println("%s, %s: %s %d.%02d".formatted(q.passenger(), q.time(),
            answer.rule(), answer.pence() / 100, answer.pence() % 100));
}

// A rule written later.
Rule senior = q -> q.passenger().equals("senior")
        ? Optional.of(new Answer("senior", 100))
        : Optional.empty();

void main() {
    var line = new ArrayList<>(List.of(child, offPeak, standard));
    ask(line, new Question("adult", "peak"));
    ask(line, new Question("child", "off-peak"));
    ask(line, new Question("adult", "off-peak"));

    line.add(1, senior); // after child
    ask(line, new Question("senior", "peak"));
}
```

</details>

<details>
<summary>Python: <code>code/fare_rules.py</code></summary>

```python
"""What does a passenger pay? The rules stand in a line, and the first one that can, answers."""

from collections.abc import Callable
from typing import NamedTuple


class Question(NamedTuple):
    passenger: str
    time: str


class Answer(NamedTuple):
    rule: str
    pence: int


type Rule = Callable[[Question], Answer | None]  # None means "not mine"


def child(q: Question) -> Answer | None:
    if q.passenger == "child":
        return Answer("child", 150)
    return None


def off_peak(q: Question) -> Answer | None:
    if q.time == "off-peak":
        return Answer("off-peak", 200)
    return None


def standard(q: Question) -> Answer | None:
    return Answer("standard", 300)


def ask(line: list[Rule], q: Question) -> None:
    """The code that asks, one rule at a time. It does not know which will answer."""
    replies = (rule(q) for rule in line)
    answer = next(r for r in replies if r)
    print(f"{q.passenger}, {q.time}: {answer.rule} {answer.pence / 100:.2f}")


# A rule written later.
def senior(q: Question) -> Answer | None:
    if q.passenger == "senior":
        return Answer("senior", 100)
    return None


def main() -> None:
    line: list[Rule] = [child, off_peak, standard]
    ask(line, Question("adult", "peak"))
    ask(line, Question("child", "off-peak"))
    ask(line, Question("adult", "off-peak"))

    line.insert(1, senior)  # after child
    ask(line, Question("senior", "peak"))


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/fare_rules.mjs</code></summary>

```javascript
// What does a passenger pay? The rules stand in a line, and the first one that can, answers.

// A rule takes a question and gives back an answer, or null for "not mine".
const child = (q) => q.passenger === 'child'
  ? { rule: 'child', pence: 150 }
  : null;
const offPeak = (q) => q.time === 'off-peak'
  ? { rule: 'off-peak', pence: 200 }
  : null;
const standard = () => ({ rule: 'standard', pence: 300 });

// The code that asks. It does not know which rule will answer.
function ask(line, q) {
  const answer = line.values() // one at a time
    .map((rule) => rule(q))
    .find((reply) => reply);
  const price = (answer.pence / 100).toFixed(2);
  console.log(`${q.passenger}, ${q.time}: ${answer.rule} ${price}`);
}

// A rule written later.
const senior = (q) => q.passenger === 'senior'
  ? { rule: 'senior', pence: 100 }
  : null;

const line = [child, offPeak, standard];
ask(line, { passenger: 'adult', time: 'peak' });
ask(line, { passenger: 'child', time: 'off-peak' });
ask(line, { passenger: 'adult', time: 'off-peak' });

line.splice(1, 0, senior); // after child
ask(line, { passenger: 'senior', time: 'peak' });
```

</details>

## Use it when

- Several rules could answer, only one should, and the set of rules changes over time.
- The code that asks should not know which rule answers.

## Skip it when

- Every rule should have its say. That is a pipeline, not a chain.
- There are two fixed cases. Write the if.
- Someone must always answer. A question can fall off the end of a chain unless the last rule answers everything.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/FareRules.java
```

```bash
python3 code/fare_rules.py
```

```bash
node code/fare_rules.mjs
```

```text
adult, peak: standard 3.00
child, off-peak: child 1.50
adult, off-peak: off-peak 2.00
senior, peak: senior 1.00
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/), or open [`page/index.html`](page/index.html) from a clone.

Four fares were asked for. Each time the first rule that could answer did, and the rules after it were never asked. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
