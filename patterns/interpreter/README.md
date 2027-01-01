# Interpreter

**Write a rule as a sentence. The program turns it into a tree and asks the tree.**

[Design patterns](../../README.md) · Behavioural pattern · **[Step through it live](https://camelcase.club/design-patterns/patterns/interpreter/page/)**

## The problem

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=0"><img src="steps/1.png" width="390" alt="Two questions, two checks in the program: Late trains; Late, not trams. Asked for now: Full, or late and not a tram. A new question, a new release."></a></p>

The control room picks out trains to watch: the late ones, then the late ones that are not trams. Each question is a check written into the program. A new question waits for a programmer.

## The pattern at work

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=5"><img src="steps/6.png" width="390" alt="The sentence: full or (late and not tram). Its tree: or, which asks full and and, which asks late and not, which asks tram. Asked about T4: or no, full no, and no, late yes, not no, tram yes. A2: yes. T4: no. Printed: T4, a tram, 4 min late: no"></a></p>

**A rule inside a rule.** A2 is full, so OR stops at the first yes. T4 is not full, so every piece is asked, and the answer is still no.

<details>
<summary>All six steps</summary>

**1. The problem.** The control room picks out trains to watch: the late ones, then the late ones that are not trams. Each question is a check written into the program. A new question waits for a programmer.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=0"><img src="steps/1.png" width="390" alt="Two questions, two checks in the program: Late trains; Late, not trams. Asked for now: Full, or late and not a tram. A new question, a new release."></a></p>

**2. A sentence becomes a tree.** Let the controller type the question: late and not tram. The program reads it once and builds a tree, one small piece for each word.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=1"><img src="steps/2.png" width="390" alt="The sentence: late and not tram. Its tree: and, which asks late and not, which asks tram. Printed: Watch: late and not tram"></a></p>

**3. Each piece asks those below.** Ask the tree about R1. AND asks LATE: yes, six minutes. Then it asks NOT, which asks TRAM: no. NOT turns that into a yes. Yes and yes: R1 is on the list.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=2"><img src="steps/3.png" width="390" alt="The sentence: late and not tram. Its tree: and, which asks late and not, which asks tram. Asked about R1: and yes, late yes, not yes, tram no. R1: yes. Printed: R1, 6 min late: yes"></a></p>

**4. The same tree, another train.** Tram T4 is late, but it is a tram: no. A2 is on time, so AND stops at the first no and never asks the rest.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=3"><img src="steps/4.png" width="390" alt="The sentence: late and not tram. Its tree: and, which asks late and not, which asks tram. Asked about A2: and no, late no. not was never asked. tram was never asked. R1: yes. T4: no. A2: no. Printed: A2, on time, full: no"></a></p>

**5. A new sentence, no new code.** Now full trains matter too. The controller types a longer sentence, with the first one inside it in brackets. The program did not change.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=4"><img src="steps/5.png" width="390" alt="The sentence: full or (late and not tram). Its tree: or, which asks full and and, which asks late and not, which asks tram. Printed: Watch: full or (late and not tram)"></a></p>

**6. A rule inside a rule.** A2 is full, so OR stops at the first yes. T4 is not full, so every piece is asked, and the answer is still no.

<p align="center"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=5"><img src="steps/6.png" width="390" alt="The sentence: full or (late and not tram). Its tree: or, which asks full and and, which asks late and not, which asks tram. Asked about T4: or no, full no, and no, late yes, not no, tram yes. A2: yes. T4: no. Printed: T4, a tram, 4 min late: no"></a></p>

</details>

## How the languages differ

The pattern is the tree and how it answers. Reading the sentence into the tree is a separate job, and often the bigger one. What differs here is who does the reading, and what the tree is made of. The tree has the same shape as in Composite. There it is things that exist: cars in a train. Here it is a sentence somebody typed, and the question carries the train being judged. All three come with one such language: a regular expression is read once, then asked about any text.

- **Java.** The tree is data: an enum for the words that look at the train, and a record for each word that joins. One switch says what every piece answers. Leave a piece out of the switch and the program does not compile. A tree of records prints itself, so what was read can be seen. The reader is written by hand and is the bigger job: 32 lines, against 15 for the pieces. The classic form puts each answer inside its own class, for a few more lines.
- **Python.** These sentences are also valid Python, so the library's own reader, ast.parse, builds the tree. That takes 12 lines, where a reader by hand took 28. One function answers, with a match on the few kinds of piece allowed. The cost is care. ast.parse takes any Python, so the program must refuse whatever is outside the small language, and match says nothing when a kind has no case. eval would read and answer in one line, but it also runs text that is not a rule at all.
- **JavaScript.** The tree is made of functions. Each piece takes a train and answers, so asking is calling, and all six pieces are six lines. The cost: such a tree cannot be printed or looked into. Plain objects and one switch can, for five more lines. The sentences are not JavaScript, so the reader is written by hand, almost line for line the same as in Java.

<details>
<summary>Java: <code>code/Watch.java</code></summary>

```java
// Which trains to watch? Somebody types a sentence, such as: late and not tram
// It is read once, into a tree of pieces. Then the tree is asked about each train.

record Train(String id, boolean tram, int late, boolean full) {}

// The pieces, one for each word. Three look at the train, and three ask other pieces.
sealed interface Rule {}
enum Look implements Rule { LATE, TRAM, FULL }
record Not(Rule part) implements Rule {}
record And(Rule left, Rule right) implements Rule {}
record Or(Rule left, Rule right) implements Rule {}

boolean ask(Rule rule, Train train) {
    return switch (rule) {
        case Look.LATE -> train.late() > 0;
        case Look.TRAM -> train.tram();
        case Look.FULL -> train.full();
        case Not(var part) -> !ask(part, train);
        case And(var left, var right) -> ask(left, train) && ask(right, train);
        case Or(var left, var right) -> ask(left, train) || ask(right, train);
    };
}

// The reader: a sentence in, a tree out. It never sees a train.
Rule read(String sentence) {
    var words = new ArrayDeque<>(new Scanner(sentence).findAll("[()]|[^ ()]+").map(MatchResult::group).toList());
    words.add("the end"); // it has a space in it, so nobody can type it as a word
    return upTo("the end", words);
}

Rule upTo(String end, Deque<String> words) {
    Rule rule = joined(words);
    String word = words.remove();
    if (!word.equals(end)) throw new IllegalArgumentException("cannot read: " + word);
    return rule;
}

Rule joined(Deque<String> words) { // "and" joins before "or" does
    Rule left = part(words);
    while (words.peek().equals("and")) {
        words.remove();
        left = new And(left, part(words));
    }
    if (!words.peek().equals("or")) return left;
    words.remove();
    return new Or(left, joined(words));
}

Rule part(Deque<String> words) {
    String word = words.remove();
    return switch (word) {
        case "late" -> Look.LATE;
        case "tram" -> Look.TRAM;
        case "full" -> Look.FULL;
        case "not" -> new Not(part(words));
        case "(" -> upTo(")", words);
        default -> throw new IllegalArgumentException("cannot read: " + word);
    };
}

void watch(String sentence, Train... trains) {
    Rule rule = read(sentence);
    IO.println("Watch: " + sentence);
    for (Train train : trains) {
        String facts = train.id() + (train.tram() ? ", a tram" : "")
                + (train.late() > 0 ? ", " + train.late() + " min late" : ", on time")
                + (train.full() ? ", full" : "");
        IO.println(facts + ": " + (ask(rule, train) ? "yes" : "no"));
    }
}

void main() {
    var r1 = new Train("R1", false, 6, false);
    var t4 = new Train("T4", true, 4, false);
    var a2 = new Train("A2", false, 0, true);
    watch("late and not tram", r1, t4, a2);
    watch("full or (late and not tram)", a2, t4);
}
```

</details>

<details>
<summary>Python: <code>code/watch.py</code></summary>

```python
"""Which trains to watch? Somebody types a sentence, such as: late and not tram

It is read once, into a tree of pieces. Then the tree is asked about each train.
"""

import ast
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Train:
    id: str
    tram: bool
    late: int
    full: bool

    def facts(self) -> str:
        tram = ", a tram" if self.tram else ""
        late = f"{self.late} min late" if self.late > 0 else "on time"
        full = ", full" if self.full else ""
        return f"{self.id}{tram}, {late}{full}"


# What each piece answers. Three look at the train, and three ask other pieces.
def ask(rule: ast.expr, train: Train) -> bool:
    match rule:
        case ast.Name("late"):
            return train.late > 0
        case ast.Name("tram"):
            return train.tram
        case ast.Name("full"):
            return train.full
        case ast.UnaryOp(ast.Not(), part):
            return not ask(part, train)
        case ast.BoolOp(ast.And(), parts):
            return all(ask(p, train) for p in parts)
        case ast.BoolOp(ast.Or(), parts):
            return any(ask(p, train) for p in parts)
    raise ValueError(f"cannot answer: {ast.unparse(rule)}")


# The reader. Python's own does the work. What is not in the small language is refused here.
WORDS = {"late", "tram", "full", "not", "and", "or", "(", ")"}
PIECES = ast.Name | ast.Load | ast.UnaryOp | ast.Not | ast.BoolOp | ast.And | ast.Or


def read(sentence: str) -> ast.expr:
    words = re.findall(r"[()]|[^ ()]+", sentence)
    for word in words:
        if word not in WORDS:
            raise ValueError(f"cannot read: {word}")
    rule = ast.parse(" ".join(words), mode="eval").body
    for piece in ast.walk(rule):
        if not isinstance(piece, PIECES):
            raise ValueError(f"cannot read: {ast.unparse(piece)}")
    return rule


def watch(sentence: str, *trains: Train) -> None:
    rule = read(sentence)
    print(f"Watch: {sentence}")
    for train in trains:
        print(f"{train.facts()}: {'yes' if ask(rule, train) else 'no'}")


def main() -> None:
    r1 = Train("R1", tram=False, late=6, full=False)
    t4 = Train("T4", tram=True, late=4, full=False)
    a2 = Train("A2", tram=False, late=0, full=True)
    watch("late and not tram", r1, t4, a2)
    watch("full or (late and not tram)", a2, t4)


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>JavaScript: <code>code/watch.mjs</code></summary>

```javascript
// Which trains to watch? Somebody types a sentence, such as: late and not tram
// It is read once, into a tree of pieces. Then the tree is asked about each train.

// The pieces, one for each word. Each is a function that takes a train and answers.
const late = (train) => train.late > 0;
const tram = (train) => train.tram;
const full = (train) => train.full;

// These three are handed other pieces, and make a piece that asks them.
const not = (part) => (train) => !part(train);
const and = (left, right) => (train) => left(train) && right(train);
const or = (left, right) => (train) => left(train) || right(train);

// The reader: a sentence in, a tree out. It never sees a train.
function read(sentence) {
  const words = sentence.match(/[()]|[^ ()]+/g) ?? [];
  words.push('the end'); // it has a space in it, so nobody can type it as a word
  return upTo('the end', words);
}

function upTo(end, words) {
  const rule = joined(words);
  const word = words.shift();
  if (word !== end) throw new Error(`cannot read: ${word}`);
  return rule;
}

function joined(words) { // "and" joins before "or" does
  let left = part(words);
  while (words[0] === 'and') {
    words.shift();
    left = and(left, part(words));
  }
  if (words[0] !== 'or') return left;
  words.shift();
  return or(left, joined(words));
}

function part(words) {
  const word = words.shift();
  switch (word) {
    case 'late': return late;
    case 'tram': return tram;
    case 'full': return full;
    case 'not': return not(part(words));
    case '(': return upTo(')', words);
    default: throw new Error(`cannot read: ${word}`);
  }
}

function facts(train) {
  const lateness = train.late > 0 ? `${train.late} min late` : 'on time';
  return `${train.id}${train.tram ? ', a tram' : ''}, ${lateness}${train.full ? ', full' : ''}`;
}

function watch(sentence, ...trains) {
  const rule = read(sentence);
  console.log(`Watch: ${sentence}`);
  for (const train of trains) {
    console.log(`${facts(train)}: ${rule(train) ? 'yes' : 'no'}`);
  }
}

const r1 = { id: 'R1', tram: false, late: 6, full: false };
const t4 = { id: 'T4', tram: true, late: 4, full: false };
const a2 = { id: 'A2', tram: false, late: 0, full: true };
watch('late and not tram', r1, t4, a2);
watch('full or (late and not tram)', a2, t4);
```

</details>

## Use it when

- People who do not write the program need to write its rules.
- New rules arrive often, and each should be a new sentence, not a new release.
- The language is small: a few words and a few ways to join them.

## Skip it when

- The questions are few and fixed. Write each as a plain check: it is far less code. In Java, three checks are 9 lines. The pieces and the reader are 47.
- The language would be large. Six words took 32 lines of Java only to read. Use a ready-made language, or a parser tool.

## Run it

From this folder. The three programs print the same lines.

```bash
java code/Watch.java
```

```bash
python3 code/watch.py
```

```bash
node code/watch.mjs
```

```text
Watch: late and not tram
R1, 6 min late: yes
T4, a tram, 4 min late: no
A2, on time, full: no
Watch: full or (late and not tram)
A2, on time, full: yes
T4, a tram, 4 min late: no
```

[Step through this pattern live](https://camelcase.club/design-patterns/patterns/interpreter/page/), or open [`page/index.html`](page/index.html) from a clone.

Six kinds of piece, one for each word. Two sentences were read into trees, and the trees answered five times. The second sentence changed no code. The program was run on OpenJDK 27.0.1, Python 3.15.3 and Node.js 26.15.1, and printed the same lines in all three.
