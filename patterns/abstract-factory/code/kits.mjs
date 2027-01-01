// Mill's ticketing has two parts that must match: the ticket and the reader. One kit makes both.

const paperTicket = () => ({ name: 'paper ticket', kind: 'paper' });
const slotReader = () => ({
  name: 'slot reader',
  reads: (ticket) => ticket.kind === 'paper',
});
const paperKit = { name: 'paper kit', makeTicket: paperTicket, makeReader: slotReader };

const card = () => ({ name: 'card', kind: 'card' });
const touchReader = () => ({
  name: 'touch reader',
  reads: (ticket) => ticket.kind === 'card',
});
const cardKit = { name: 'card kit', makeTicket: card, makeReader: touchReader };

function setUp(station, kit) {
  console.log(`${station} is set up with the ${kit.name}`);
  // Names no kind of ticket or reader. It asks the kit.
  const ticket = kit.makeTicket();
  console.log(`The machine sells a ${ticket.name}`);
  const reader = kit.makeReader();
  console.log(`The gate gets a ${reader.name}`);
  if (reader.reads(ticket)) {
    console.log(`The ${reader.name} reads the ${ticket.name}: the gate opens`);
  } else {
    console.log(`The ${reader.name} cannot read the ${ticket.name}: the gate stays shut`);
  }
}

setUp('Mill', paperKit);
setUp('Mill', cardKit);
