// Every stop goes the same way. The order is written once. A kind of train is one step, passed in.

function stopAt(station, name, openDoors) {
  console.log(`${name} arrives at ${station}`);
  openDoors(name); // the one step left open
  console.log(`${name} waits 20 seconds`);
  console.log(`${name} closes its doors`);
  console.log(`${name} departs`);
}

const metroTrain = (doors) => (name) =>
  console.log(`${name} opens all ${doors} doors`);

// The door asked for is the one where someone pressed the button.
const tram = (asked) => (name) =>
  console.log(`${name} opens door ${asked} only`);

stopAt('Park', 'R1', metroTrain(6));
stopAt('Park', 'T4', tram(2));
