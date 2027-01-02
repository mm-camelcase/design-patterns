<h1 align="center">Design patterns</h1>

<p align="center">
  <strong>The Gang of Four patterns in Java, Python and JavaScript, set in a metro.</strong><br>
  Each pattern is one small problem from a metro, solved in three languages, with a picture you step through. Every page shows where the languages part: why one needs five classes and another a single function.
</p>

<p align="center">
  <a href="https://github.com/mm-camelcase/design-patterns/actions/workflows/check.yml"><img alt="make check" src="https://github.com/mm-camelcase/design-patterns/actions/workflows/check.yml/badge.svg"></a>
  <img alt="Java" src="https://img.shields.io/badge/Java-orange?logo=openjdk&logoColor=white">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white">
  <img alt="Node.js" src="https://img.shields.io/badge/Node.js-5FA04E?logo=nodedotjs&logoColor=white">
</p>

<p align="center">
  <a href="https://camelcase.club/design-patterns/">Step through them live</a> ·
  <a href="#the-patterns">The patterns</a> ·
  <a href="#how-the-languages-compare">How the languages compare</a> ·
  <a href="#how-a-page-works">How a page works</a> ·
  <a href="#run-it">Run it</a> ·
  <a href="#scope">Scope</a> ·
  <a href="AGENTS.md">For agents</a>
</p>

<p align="center">
  <a href="https://camelcase.club/design-patterns/"><img src="docs/readme/metro-map.png" width="880" alt="A metro map drawn as a control room screen, with six lines and the twenty-three patterns named at the part of the metro each one uses. On the map: Observer at a train arriving at Park, Strategy where two ways to Harbour part, Iterator on the Red line, State at a gate, Composite at a train of two units, Mediator at the junction, Singleton at the network clock, Template Method at a tram standing at a stop, Factory Method at a train leaving the depot, Abstract Factory and Bridge at Mill station, and Visitor on the Red line past the junction. A key names the rest under the departure board, the control room, the timetable, the fares and the trip planner."></a>
</p>

**Status:** reference build. Twenty-three patterns, each written in three languages and run on OpenJDK 27, Python 3.15 and Node.js 26.

**Stack:** Java 27, Python 3.15, Node.js 26, and GSAP 3.15 for the pictures. The programs use only each language's standard library.

## What it shows

- **One problem, three languages.** Each pattern has one program in Java, Python and JavaScript, and all three print the same lines. See [`patterns/strategy/code/`](patterns/strategy/code/) and its [`expected.txt`](patterns/strategy/expected.txt).
- **Where the languages part.** Builder needs a class of its own in Java. In Python, one call with named parts does the job. Each page says why, in [How the languages differ](patterns/builder/README.md#how-the-languages-differ).
- **A picture that follows the code.** Every page steps through six pictures, the problem first. The [live page for Observer](https://camelcase.club/design-patterns/patterns/observer/page/) shows a train arriving and everyone on the station's list being told. The same steps are in its [README](patterns/observer/README.md) as stills.
- **When to leave a pattern out.** Every page has a short list under [Skip it when](patterns/singleton/README.md#skip-it-when).
- **Nothing shown that did not run.** [`tools/check.py`](tools/check.py) runs all 69 programs and compares what they print with what the pages say.

## Run it

Run any program on its own. It needs nothing installed but the language.

```bash
java patterns/observer/code/Arrivals.java
```

```bash
python3 patterns/observer/code/arrivals.py
```

```bash
node patterns/observer/code/arrivals.mjs
```

Every pattern has a live page at [camelcase.club/design-patterns](https://camelcase.club/design-patterns/). From a clone, open [`index.html`](index.html) in a browser, or any pattern's `page/index.html`.

## The patterns

<!-- patterns:start -->
<table>
<tr>
<th colspan="2" align="left">Creational</th>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/#beat=2"><img src="patterns/abstract-factory/steps/3.png" width="170" alt="The set-up of Mill was handed the paper kit. The kit made the ticket: a paper ticket. The kit made the reader: a slot reader. The gate is shut. The gate gets a slot reader"></a></td>
<td><a href="patterns/abstract-factory/"><strong>Abstract Factory</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/abstract-factory/page/">step through it</a><br>Things that must match are made by one kit. Swap the kit, swap them all.<br><sub>In the metro: A station's ticket and its gate reader must match. One kit makes both.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/builder/page/#beat=4"><img src="patterns/builder/steps/5.png" width="170" alt="Journey 2. from: Park, to: Harbour, via: Mill, step-free: yes, after: 09:30. The check passed. The journey is made, and fixed: Park to Harbour via Mill, step-free, after 09:30."></a></td>
<td><a href="patterns/builder/"><strong>Builder</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/builder/page/">step through it</a><br>Name the parts, check them once, then make the thing.<br><sub>In the metro: Name a journey's parts, check them once, then make it.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/factory-method/page/#beat=2"><img src="patterns/factory-method/steps/3.png" width="170" alt="The routine has three steps, in order: make, check doors, send out. To make a train it asks the line. The Amber line runs metro trains. It made A2, with 6 doors, none checked, now at the depot. The routine holds a train, A2. A2 is a metro train"></a></td>
<td><a href="patterns/factory-method/"><strong>Factory Method</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/factory-method/page/">step through it</a><br>Shared code asks for a new object. Each kind decides what is made.<br><sub>In the metro: Every line adds a train the same way. Each kind of line makes its own kind.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/prototype/page/#beat=4"><img src="patterns/prototype/steps/5.png" width="170" alt="Weekday: its own rows, 06:00 Red, 06:10 Blue, 06:20 Red. First train 06:00. Saturday: its own rows, 06:00 Red, 06:10 Blue, 06:20 Red."></a></td>
<td><a href="patterns/prototype/"><strong>Prototype</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/prototype/page/">step through it</a><br>Make a new object by copying one you have.<br><sub>In the metro: Copy the weekday timetable to make Saturday's. The original must not move.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/singleton/page/#beat=4"><img src="patterns/singleton/steps/5.png" width="170" alt="One network clock: 08:05. Park board: holds the clock, last read 08:05. Harbour board: holds the clock, last read 08:05."></a></td>
<td><a href="patterns/singleton/"><strong>Singleton</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/singleton/page/">step through it</a><br>Make sure there is only one, and hand everyone that one.<br><sub>In the metro: One clock for the whole network.</sub></td>
</tr>
<tr>
<th colspan="2" align="left">Structural</th>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/adapter/page/#beat=4"><img src="patterns/adapter/steps/5.png" width="170" alt="The board asks for line and minutes. The train feed answers with line and minutes and is joined to it. The bus feed answers with route and seconds. The adapter joins it to the board. The bus feed said route 42, seconds 240. The adapter answered line Bus 42, minutes 4. The board has shown Red, 3 min; Bus 42, 4 min."></a></td>
<td><a href="patterns/adapter/"><strong>Adapter</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/adapter/page/">step through it</a><br>Make one thing answer to the names another thing expects.<br><sub>In the metro: Show the bus company's feed on the departure board, without changing either.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/bridge/page/#beat=4"><img src="patterns/bridge/steps/5.png" width="170" alt="Kinds: single, one journey; day pass, any number. Joined so far: single to paper, day pass to card, single to card, day pass to paper. In use: ticket 4. Its paper holds 1. The gate opens. A day pass on paper: journey 1, the gate opens"></a></td>
<td><a href="patterns/bridge/"><strong>Bridge</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/bridge/page/">step through it</a><br>When a thing varies in two ways, write each way once and join them. Any pair works.<br><sub>In the metro: A single or a day pass, on paper, a card or a phone. Any kind works on any carrier.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/composite/page/#beat=3"><img src="patterns/composite/steps/4.png" width="170" alt="unit A: car A1, 40 seats; car A2, 56 seats; car A3, 40 seats. unit B: car B1, 40 seats; car B2, 56 seats. &quot;seats?&quot; goes to train. train answers 232. unit A answers 136. unit B answers 96. It printed: train: 232 seats"></a></td>
<td><a href="patterns/composite/"><strong>Composite</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/composite/page/">step through it</a><br>Treat one thing and a group of things the same way.<br><sub>In the metro: A train is units, a unit is cars. Ask any of them for its seats the same way.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/decorator/page/#beat=5"><img src="patterns/decorator/steps/6.png" width="170" alt="Gate, fare 4.00. The fare, from the middle out: single, gives 3.00; peak +1.00, gives 4.00; railcard half, gives 2.00; airport +2.00, gives 4.00"></a></td>
<td><a href="patterns/decorator/"><strong>Decorator</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/decorator/page/">step through it</a><br>Add to what an object does by wrapping it.<br><sub>In the metro: Wrap a fare: peak, airport, railcard. The order changes the price.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/facade/page/#beat=4"><img src="patterns/facade/steps/5.png" width="170" alt="The app asked the door: Park to Harbour after 09:00. Behind the door: Routes via Central, Red, 14 minutes. Timetable 09:04. Fares 3.00. The app got back: Park to Harbour: leave 09:04, arrive 09:18, 3.00"></a></td>
<td><a href="patterns/facade/"><strong>Facade</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/facade/page/">step through it</a><br>Put one simple door in front of several parts.<br><sub>In the metro: One call plans a trip. The route finder, the timetable and the fares stay behind it.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/flyweight/page/#beat=3"><img src="patterns/flyweight/steps/4.png" width="170" alt="20,000 rows, 46 objects, where there were 40,000. Row 0, 05:00: points at Red in the pool. Row 6, 05:06: points at Red in the pool. shared: 20000 rows, 46 station and line objects"></a></td>
<td><a href="patterns/flyweight/"><strong>Flyweight</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/flyweight/page/">step through it</a><br>Share what is the same, so thousands of objects stay small.<br><sub>In the metro: 20,000 timetable rows share 46 stations and lines.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/proxy/page/#beat=3"><img src="patterns/proxy/steps/4.png" width="170" alt="The board, the stand-in and the live feed, in a line. The feed was not reached. The stand-in has kept: Park, Red 3 min. The feed has been asked 1 time. Park: Red in 3 min"></a></td>
<td><a href="patterns/proxy/"><strong>Proxy</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/proxy/page/">step through it</a><br>Put a stand-in in front of the real thing, with the same face.<br><sub>In the metro: A stand-in for the slow live feed that remembers each answer.</sub></td>
</tr>
<tr>
<th colspan="2" align="left">Behavioural</th>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/#beat=2"><img src="patterns/chain-of-responsibility/steps/3.png" width="170" alt="The question is child, off-peak. The rules in line: Child, Off-peak, Standard. Child answers 1.50. Never asked: Off-peak, Standard."></a></td>
<td><a href="patterns/chain-of-responsibility/"><strong>Chain of Responsibility</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/chain-of-responsibility/page/">step through it</a><br>Pass a question along a line until one of them answers.<br><sub>In the metro: Fare rules stand in a line. The first that applies answers.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/command/page/#beat=4"><img src="patterns/command/steps/5.png" width="170" alt="Red line: Park, Central, Mill, Harbour. R1 at Park is held. Stops are Park, Central, Mill, Harbour. On the log, newest first: hold R1 at Park. undo: stops are Park, Central, Mill, Harbour"></a></td>
<td><a href="patterns/command/"><strong>Command</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/command/page/">step through it</a><br>Turn an action into an object you can keep, queue and undo.<br><sub>In the metro: Control room orders that can be logged and undone.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/interpreter/page/#beat=5"><img src="patterns/interpreter/steps/6.png" width="170" alt="The sentence: full or (late and not tram). Its tree: or, which asks full and and, which asks late and not, which asks tram. Asked about T4: or no, full no, and no, late yes, not no, tram yes. A2: yes. T4: no. Printed: T4, a tram, 4 min late: no"></a></td>
<td><a href="patterns/interpreter/"><strong>Interpreter</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/interpreter/page/">step through it</a><br>Write a rule as a sentence. The program turns it into a tree and asks the tree.<br><sub>In the metro: The control room types which trains to watch. The sentence becomes a tree that answers.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/iterator/page/#beat=5"><img src="patterns/iterator/steps/6.png" width="170" alt="The line: Park, express stop; Grove; Central, express stop; Mill; Harbour, express stop. The forwards walker has given Park, Grove. The backwards walker has given Harbour, Mill. Printed: two walkers: Grove and Mill"></a></td>
<td><a href="patterns/iterator/"><strong>Iterator</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/iterator/page/">step through it</a><br>Give out the items one at a time, however they are kept.<br><sub>In the metro: Walk a line's stations forwards, express or backwards.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/mediator/page/#beat=3"><img src="patterns/mediator/steps/4.png" width="170" alt="R1 is past the junction. B1 is in the junction. The control room: junction B1, waiting nobody. B1 is told: go"></a></td>
<td><a href="patterns/mediator/"><strong>Mediator</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/mediator/page/">step through it</a><br>Let objects talk to one go‑between, not to each other.<br><sub>In the metro: Two trains want one junction. They ask the control room, not each other.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/memento/page/#beat=4"><img src="patterns/memento/steps/5.png" width="170" alt="Service plan: 12 trains an hour, stops Park, Central, Mill, Harbour. The snapshot is open inside the plan. The control room holds nothing. Last printed: plan: 6 trains an hour, stops Park, Central, Harbour"></a></td>
<td><a href="patterns/memento/"><strong>Memento</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/memento/page/">step through it</a><br>Keep a sealed copy of an object's state, to put back later.<br><sub>In the metro: Save the service plan before a disruption and put it back after.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/observer/page/#beat=3"><img src="patterns/observer/steps/4.png" width="170" alt="Park. Red 09:14. 1 board, 2 control, 3 timetable"></a></td>
<td><a href="patterns/observer/"><strong>Observer</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/observer/page/">step through it</a><br>One object announces. It does not know who is listening.<br><sub>In the metro: A train arrives. The board, the control room and the timetable all hear.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/state/page/#beat=2"><img src="patterns/state/steps/3.png" width="170" alt="What happened: tap. The state open says: already open. The gate still holds the state open. Printed: tap: already open"></a></td>
<td><a href="patterns/state/"><strong>State</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/state/page/">step through it</a><br>Let an object change what it does when its state changes.<br><sub>In the metro: A gate is closed, open or out of order. The same tap does different things.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/strategy/page/#beat=3"><img src="patterns/strategy/steps/4.png" width="170" alt="Park to Harbour. via Central: 14 min, 1 change. direct: 19 min, 0 changes. via Mill: 24 min, 1 change, step-free. The planner holds the rule fewest changes. fewest changes: direct, 19 min"></a></td>
<td><a href="patterns/strategy/"><strong>Strategy</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/strategy/page/">step through it</a><br>The job stays. The rule that does it can be swapped.<br><sub>In the metro: Route choice: fastest, fewest changes or step-free.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/template-method/page/#beat=2"><img src="patterns/template-method/steps/3.png" width="170" alt="R1, a metro train, is at Park. Doors open: 1, 2, 3, 4, 5, 6. The stop has five steps, in order: arrive, open doors, wait, close doors, depart. Run so far: arrive, open doors. The metro train fills in open doors: all doors. R1 opens all 6 doors"></a></td>
<td><a href="patterns/template-method/"><strong>Template Method</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/template-method/page/">step through it</a><br>Write the order of the steps once. Leave one step open.<br><sub>In the metro: Every stop runs the same five steps. Only how the doors open differs.</sub></td>
</tr>
<tr>
<td width="190"><a href="https://camelcase.club/design-patterns/patterns/visitor/page/#beat=2"><img src="patterns/visitor/steps/3.png" width="170" alt="The line: Mill, 2 platforms; track, 2 km; junction; track, 3 km; Harbour, 3 platforms. The job: Inspection. Its rows: station, 2 h a platform; track, 1 h a km; junction, 5 h. At Mill: 4 h. At track: 2 h. At junction: 5 h. Tally: 11 h. Printed: Inspect junction: 5 hours"></a></td>
<td><a href="patterns/visitor/"><strong>Visitor</strong></a> · <a href="https://camelcase.club/design-patterns/patterns/visitor/page/">step through it</a><br>Write each job once, outside the things it visits. A new job changes none of them.<br><sub>In the metro: Three jobs walk the Red line from Mill to Harbour. Each is written once, outside the parts it visits.</sub></td>
</tr>
</table>
<!-- patterns:end -->

## How the languages compare

The same pattern, as each language would write it.

<!-- compare:start -->
| Pattern | Java | Python | JavaScript |
| --- | --- | --- | --- |
| [Abstract Factory](patterns/abstract-factory/) | An interface and a class for each kit | A dataclass that holds two classes | An object that holds two functions |
| [Builder](patterns/builder/) | A builder class | Keyword arguments with usual values | An options object with usual values |
| [Factory Method](patterns/factory-method/) | A subclass that writes the making | A class handed over and called | A function that returns a new object |
| [Prototype](patterns/prototype/) | The full copy is written by hand | `copy.copy` and `copy.deepcopy` | `structuredClone`, which hands back plain data |
| [Singleton](patterns/singleton/) | An enum with one value | A value at the top of a module, which runs once | An object at the top of a module, which loads once |
| [Adapter](patterns/adapter/) | A small record that meets our interface and calls theirs | A function that gives back a function | A function that gives back a function |
| [Bridge](patterns/bridge/) | An interface for one side, an abstract class for the other | A function for each kind, a class for each carrier | Functions that keep what they are handed |
| [Composite](patterns/composite/) | A car and a group share an interface | Two classes with nothing above them; both answer `part.seats` | Plain objects and one function that calls itself |
| [Decorator](patterns/decorator/) | One small type for each extra | Functions that wrap functions; `@` is a cousin | Functions that wrap functions |
| [Facade](patterns/facade/) | One class in front of three | One function in a module | One exported function |
| [Flyweight](patterns/flyweight/) | A pool in a map; the JDK does the same for small whole numbers | `functools.cache` around the class is the whole pool | A short function around a `Map`; each shared object is frozen |
| [Proxy](patterns/proxy/) | A class with the feed's interface; `java.lang.reflect.Proxy` makes one for interfaces only | A class with the same method; nothing declares the match | A function that makes the stand-in; the built-in `Proxy` fails on `#private` fields |
| [Chain of Responsibility](patterns/chain-of-responsibility/) | A list of functions; a stream stops at the first answer | A list of functions and `next()` | A list of functions; `values()` asks them one at a time |
| [Command](patterns/command/) | A record that holds two functions: run and undo | A small dataclass that holds the two | An object written on the spot, with two arrow functions |
| [Interpreter](patterns/interpreter/) | Records, an enum and one switch | The library's own reader and one match | Functions that return functions |
| [Iterator](patterns/iterator/) | `Iterable` and the for-each loop | A function with `yield` | A generator and `for...of` |
| [Mediator](patterns/mediator/) | A go-between object | The same | The same |
| [Memento](patterns/memento/) | A nested class the compiler keeps shut | A tuple: anyone can read it, nobody can change it | An object with one function, the old values closed inside it |
| [Observer](patterns/observer/) | A named listener type and a list | A list of functions | The built-in `EventEmitter` |
| [State](patterns/state/) | An enum whose values carry behaviour | A table of moves | The same table |
| [Strategy](patterns/strategy/) | A one-method interface and lambdas | A function | A function |
| [Template Method](patterns/template-method/) | A `final` method in an abstract class holds the order | The same shape; `@final` is only a mark | One function holds the order; the step is passed in |
| [Visitor](patterns/visitor/) | A sealed interface, and one switch in each job | One match in each job, with a case that refuses | A class with a method named for each kind |
<!-- compare:end -->

## How a page works

Every pattern has the same page, in the same order.

- **The problem comes first.** The first picture shows what goes wrong without the pattern.
- **Six steps, one picture.** Each step changes one thing in the picture and says what changed in two sentences.
- **The picture is drawn as a control room screen.** Lines, stations and trains are thin lit lines. Only what is live is bright, and each object keeps one colour.
- **Code on request.** The page shows one language at a time, with the lines of the current step lit in the colour of the object that owns them.
- **The same world throughout.** Lines, stations, trains, tickets, gates, departure boards, the control room and the timetable appear in every pattern, so each new page starts from something familiar.

## Scope

All twenty-three Gang of Four patterns, in three languages: Abstract Factory, Builder, Factory Method, Prototype, Singleton, Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy, Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method and Visitor. The names and the intent of each pattern come from the book by Gamma, Helm, Johnson and Vlissides. The problems, code, pictures and words are written here.

## Work on it

```bash
make check
```

It runs the tools' own tests, runs every program in all three languages and compares the output, and checks that every README and the site's home page match the pages and that the map names every pattern. It uses `java`, `python3` and `node` from the path. `make check DOCKER=1` runs Python and Node.js in their official images, and `JAVA`, `PYTHON` or `NODE` names another command for a language.

The same check runs on every pull request and on every change to `main`, on Java 27, Python 3.15 and Node.js 26.

## Licence

[MIT](LICENSE)
