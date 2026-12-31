// A journey is asked for in one call, its parts named in one object. The parts are checked, then the journey is made.

function makeJourney({
  from,
  to,
  via = null,
  stepFree = false,
  after = null,
}) {
  if (from == null || to == null) throw new Error('from and to must both be given');
  if (from === to) throw new Error(`from and to are both ${from}`);
  return Object.freeze({ from, to, via, stepFree, after });
}

function describe({ from, to, via, stepFree, after }) {
  return `${from} to ${to}`
    + (via === null ? '' : ` via ${via}`)
    + (stepFree ? ', step-free' : '')
    + (after === null ? '' : `, after ${after}`);
}

console.log(describe(makeJourney({ from: 'Park', to: 'Harbour' })));
console.log(describe(makeJourney({
  from: 'Park',
  to: 'Harbour',
  via: 'Mill',
  stepFree: true,
  after: '09:30',
})));
try {
  console.log(describe(makeJourney({ from: 'Park', to: 'Park' })));
} catch (refused) {
  console.log(`refused: ${refused.message}`);
}
