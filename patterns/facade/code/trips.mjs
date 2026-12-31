// Planning a trip takes three services. The app asks one door, and the door asks the three.

const routes = {
  'Park to Harbour': { stops: ['Park', 'Central', 'Harbour'], line: 'Red', minutes: 14 },
  'Mill to Harbour': { stops: ['Mill', 'Harbour'], line: 'Blue', minutes: 12 },
};
const findRoute = (start, finish) => routes[`${start} to ${finish}`];

// The first train past the hour, then one every ten minutes.
const first = { 'Red from Park': 4, 'Blue from Mill': 0 };
function nextTrain(line, start, after) {
  const due = first[`${line} from ${start}`];
  return after + (due - after % 10 + 10) % 10;
}

// In pence: 1.00, and 1.00 more for each zone crossed.
const zones = { Park: 3, Central: 2, Mill: 2, Harbour: 1 };
function fareFor(stops) {
  let pence = 100;
  for (let i = 1; i < stops.length; i++)
    pence += 100 * Math.abs(zones[stops[i]] - zones[stops[i - 1]]);
  return pence;
}

const two = n => String(Math.floor(n)).padStart(2, '0');
const clock = minutes => `${two(minutes / 60 % 24)}:${two(minutes % 60)}`;

// The door.
export function planTrip(start, finish, after) {
  const route = findRoute(start, finish);
  const leave = nextTrain(route.line, start, after);
  const fare = fareFor(route.stops);
  return `${start} to ${finish}: `
    + `leave ${clock(leave)}, `
    + `arrive ${clock(leave + route.minutes)}, `
    + (fare / 100).toFixed(2);
}

// Times are minutes after midnight.
console.log(planTrip('Park', 'Harbour', 9 * 60));
console.log(planTrip('Mill', 'Harbour', 9 * 60 + 5));
