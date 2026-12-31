// The control room gives two orders, then takes them back, newest first. It never looks inside one.

const controlRoom = {
  log: [],

  run(order) {
    console.log(`${order.name}: ${order.run()}`);
    this.log.push(order);
  },

  undo() {
    const order = this.log.pop();
    console.log(`undo: ${order.undo()}`);
  },
};

const redLine = {
  stations: ['Park', 'Central', 'Mill', 'Harbour'],
  skipped: new Set(),
  r1: 'running',

  hold() {
    this.r1 = 'held';
    return `R1 is ${this.r1}`;
  },

  release() {
    this.r1 = 'running';
    return `R1 is ${this.r1}`;
  },

  skip(station) {
    this.skipped.add(station);
    return this.stops();
  },

  restore(station) {
    this.skipped.delete(station);
    return this.stops();
  },

  stops() {
    return `stops are ${this.stations.filter((s) => !this.skipped.has(s)).join(', ')}`;
  },
};

const hold = {
  name: 'hold R1 at Park',
  run: () => redLine.hold(),
  undo: () => redLine.release(),
};
controlRoom.run(hold);

const skip = {
  name: 'skip Mill',
  run: () => redLine.skip('Mill'),
  undo: () => redLine.restore('Mill'),
};
controlRoom.run(skip);

controlRoom.undo();
controlRoom.undo();
