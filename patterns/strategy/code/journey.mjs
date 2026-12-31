// A planner is asked for the best way from Park to Harbour. The rule it holds decides.

const fastest = (ways) => ways.toSorted((a, b) => a.minutes - b.minutes)[0];
const fewestChanges = (ways) => ways.toSorted((a, b) => a.changes - b.changes)[0];
const stepFree = (ways) => ways.find((way) => way.stepFree);

class Planner {
  constructor(ways) {
    this.ways = ways;
  }

  use(label, rule) {
    this.label = label;
    this.rule = rule;
  }

  plan() {
    const best = this.rule(this.ways);
    console.log(`${this.label}: ${best.name}, ${best.minutes} min`);
  }
}

const planner = new Planner([
  { name: 'via Central', minutes: 14, changes: 1, stepFree: false },
  { name: 'direct', minutes: 19, changes: 0, stepFree: false },
  { name: 'via Mill', minutes: 24, changes: 1, stepFree: true },
]);

planner.use('fastest', fastest);
planner.plan();

planner.use('fewest changes', fewestChanges);
planner.plan();

planner.use('step-free', stepFree);
planner.plan();

// Central is closed today: one more rule, written where it is used.
planner.use('not via Central', (ways) => ways
  .filter((way) => way.name !== 'via Central')
  .toSorted((a, b) => a.minutes - b.minutes)[0]);
planner.plan();
