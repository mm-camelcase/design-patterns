// Every board must show the same time, so the network has one clock. Whoever asks is handed that one.

const networkClock = { // the only one
  now: Temporal.PlainTime.from('08:00'),

  time() {
    return this.now.toString({ smallestUnit: 'minute' });
  },

  moveOn(minutes) {
    this.now = this.now.add({ minutes });
  },
};

class Board {
  constructor(place) {
    this.place = place;
    this.clock = networkClock;
  }

  show() {
    console.log(`${this.place} board: ${this.clock.time()}`);
  }
}

// Nobody hands the control room the clock. It asks for it, as the boards do.
function controlRoomMovesOn(minutes) {
  networkClock.moveOn(minutes);
}

const park = new Board('Park');
park.show();
const harbour = new Board('Harbour');
harbour.show();

controlRoomMovesOn(5);
park.show();
harbour.show();

const same = park.clock === harbour.clock;
console.log(`same clock: ${same}`);
