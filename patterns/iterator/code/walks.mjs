// A line keeps its stations to itself and hands out walkers. Each gives the next station when asked.

class Line {
  #stations;

  constructor(...stations) {
    this.#stations = stations;
  }

  [Symbol.iterator]() {
    return this.#stations.values(); // forwards
  }

  *express() {
    for (const station of this.#stations) {
      if (station.express) yield station;
    }
  }

  *backwards() {
    for (let i = this.#stations.length - 1; i >= 0; i--) {
      yield this.#stations[i];
    }
  }
}

// The one loop. It asks for the next station until there are no more.
function walk(label, stations) {
  for (const station of stations) {
    console.log(`${label}: ${station.name}`);
  }
}

const line = new Line(
  { name: 'Park', express: true },
  { name: 'Grove', express: false },
  { name: 'Central', express: true },
  { name: 'Mill', express: false },
  { name: 'Harbour', express: true },
);

walk('forwards', line);
walk('express', line.express());

// Two walkers on one line, each asked by hand.
const forwards = Iterator.from(line);
const backwards = line.backwards();
console.log(`two walkers: ${forwards.next().value.name} and ${backwards.next().value.name}`);
console.log(`two walkers: ${forwards.next().value.name} and ${backwards.next().value.name}`);
