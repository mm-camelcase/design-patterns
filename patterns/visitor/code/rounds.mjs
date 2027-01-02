// Three jobs on one stretch of line: an inspection, a list of its stations, the length of its track.
// Each job is written once, outside the parts. It is handed every part, and the kind picks what is done.

class Inspection {
  #total = 0;

  station({ name, platforms }) { this.#add(name, 2 * platforms); }
  track({ km }) { this.#add('track', km); }
  junction() { this.#add('junction', 5); }

  #add(where, hours) {
    this.#total += hours;
    console.log(`Inspect ${where}: ${hours} hours`);
  }

  result() { return `Inspection: ${this.#total} hours`; }
}

class StationList {
  #names = [];

  station({ name }) { this.#names.push(name); }
  track() {}
  junction() {}

  result() { return `Stations: ${this.#names.join(', ')}`; }
}

// Written later. No part was opened for it.
class TrackLength {
  #total = 0;

  station() {}
  track({ km }) { this.#total += km; }
  junction() {}

  result() { return `Track: ${this.#total} km`; }
}

// A part's kind is a word, and the word is the name of the method that is called.
function walk(line, job) {
  for (const part of line) job[part.kind](part);
  console.log(job.result());
}

// The parts. None of them knows about any job.
const line = [
  { kind: 'station', name: 'Mill', platforms: 2 },
  { kind: 'track', km: 2 },
  { kind: 'junction' },
  { kind: 'track', km: 3 },
  { kind: 'station', name: 'Harbour', platforms: 3 },
];

walk(line, new Inspection());
walk(line, new StationList());
walk(line, new TrackLength());
