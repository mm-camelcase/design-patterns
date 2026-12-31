// Two lines meet at one junction. Each train knows the control room, and no other train.

class ControlRoom {
  #waiting = [];
  #holder = null; // null while the junction is free

  request(train) {
    if (this.#holder === null) {
      this.#holder = train;
      return true;
    }
    this.#waiting.push(train);
    return false;
  }

  release(train) {
    if (train !== this.#holder) return;
    this.#holder = null;
    if (this.#waiting.length > 0) {
      this.#holder = this.#waiting.shift();
      this.#holder.go();
    }
  }
}

class Train {
  #name;
  #control;

  constructor(name, control) {
    this.#name = name;
    this.#control = control;
  }

  ask() {
    const answer = this.#control.request(this) ? 'go' : 'wait';
    console.log(`${this.#name} asks for the junction: ${answer}`);
  }

  go() {
    console.log(`${this.#name} is told: go`);
  }

  reportClear() {
    console.log(`${this.#name} is clear of the junction`);
    this.#control.release(this);
  }
}

const control = new ControlRoom();
const r1 = new Train('R1', control);
const b1 = new Train('B1', control);

r1.ask();
b1.ask();
r1.reportClear();
b1.reportClear();

const r2 = new Train('R2', control); // a third train
r2.ask();
