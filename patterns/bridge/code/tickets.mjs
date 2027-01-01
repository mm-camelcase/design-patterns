// A ticket varies in two ways. Its kind is the rule for using it. Its carrier keeps its journeys.
// Each kind is written once and each carrier is written once. A ticket joins one to the other.

function paper() {
  let stamps = '';
  return {
    name: 'paper',
    journeys: () => stamps.length,
    record() { stamps += '|'; },
  };
}

function card() {
  let chip = 0;
  return {
    name: 'a card',
    journeys: () => chip,
    record() { chip += 1; },
  };
}

function phone() {
  const app = [];
  return {
    name: 'a phone',
    journeys: () => app.length,
    record() { app.push(new Date()); },
  };
}

function ticket(kind, carrier, allows) {
  const name = `${kind} on ${carrier.name}`;
  return {
    use() {
      if (allows(carrier.journeys())) {
        carrier.record();
        console.log(`${name}: journey ${carrier.journeys()}, the gate opens`);
      } else {
        console.log(`${name}: used up, the gate stays shut`);
      }
    },
  };
}

const single = (carrier) => // one journey
  ticket('A single', carrier, (used) => used === 0);

const dayPass = (carrier) => // any number
  ticket('A day pass', carrier, () => true);

const first = single(paper());
first.use();
first.use();
const second = dayPass(card());
second.use();
second.use();
single(card()).use();
dayPass(paper()).use();
single(phone()).use();
dayPass(phone()).use();
