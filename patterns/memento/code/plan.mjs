// Disruption: the service plan changes fast, then goes back exactly as it was.
// In between, the control room holds a snapshot of the plan and never reads it.

class Plan {
  #trains; // an hour
  #stops; // in order

  constructor(trains, stops) {
    this.#trains = trains;
    this.#stops = [...stops];
  }

  changeTrains(trains) {
    this.#trains = trains;
  }

  skip(stop) {
    const at = this.#stops.indexOf(stop);
    if (at >= 0) this.#stops.splice(at, 1);
  }

  // The old values live on inside restore. Nothing else can reach them.
  save() {
    const trains = this.#trains;
    const stops = [...this.#stops]; // a copy
    const restore = () => {
      this.#trains = trains;
      this.#stops = [...stops];
    };
    return { restore };
  }

  toString() {
    const stops = this.#stops.join(', ');
    return `plan: ${this.#trains} trains an hour, stops ${stops}`;
  }
}

// The control room
const plan = new Plan(12, ['Park', 'Central', 'Mill', 'Harbour']);
console.log(`${plan}`);
const snapshot = plan.save();

plan.changeTrains(6);
plan.skip('Mill');
console.log(`${plan}`);

snapshot.restore();
console.log(`${plan}`);
