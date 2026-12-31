// How many seats? A car, a unit and a train all take the same question.

function seats(part) {
  if (!part.parts) return part.seats; // a car
  return part.parts.reduce((sum, inner) => sum + seats(inner), 0); // a group
}

function ask(part) {
  console.log(`${part.name}: ${seats(part)} seats`);
}

const carA1 = { name: 'car A1', seats: 40 };
const unitA = {
  name: 'unit A',
  parts: [carA1, { name: 'car A2', seats: 56 }, { name: 'car A3', seats: 40 }],
};
const unitB = {
  name: 'unit B',
  parts: [{ name: 'car B1', seats: 40 }, { name: 'car B2', seats: 56 }],
};
const train = { name: 'train', parts: [unitA, unitB] };

ask(carA1);
ask(unitA);
ask(train);

unitB.parts.push({ name: 'car B3', seats: 40 });
ask(train);
