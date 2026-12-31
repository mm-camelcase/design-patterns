// A train arrives at a station. Whoever asked to be told, is told.
import { EventEmitter } from 'node:events';

class Station extends EventEmitter {
  constructor(name) {
    super();
    this.name = name;
  }

  arrive(line, time) {
    console.log(`${this.name}: ${line} train in at ${time}`);
    this.emit('arrival', { line, station: this.name, time });
  }
}

class DepartureBoard {
  show = (arrival) => {
    console.log(`  board: ${arrival.line} train at ${arrival.station}, ${arrival.time}`);
  };
}

class ControlRoom {
  log = (arrival) => {
    console.log(`  control: ${arrival.line} at ${arrival.station} logged`);
  };
}

class Timetable {
  tick = (arrival) => {
    console.log(`  timetable: ${arrival.time} ${arrival.line} ticked`);
  };
}

const park = new Station('Park');
const board = new DepartureBoard();
const control = new ControlRoom();
const timetable = new Timetable();

park.on('arrival', board.show);
park.on('arrival', control.log);
park.on('arrival', timetable.tick);
park.arrive('Red', '09:14');

park.off('arrival', board.show); // the board is switched off for repair
park.arrive('Blue', '09:20');
