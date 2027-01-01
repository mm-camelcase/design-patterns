// Which trains to watch? Somebody types a sentence, such as: late and not tram
// It is read once, into a tree of pieces. Then the tree is asked about each train.

// The pieces, one for each word. Each is a function that takes a train and answers.
const late = (train) => train.late > 0;
const tram = (train) => train.tram;
const full = (train) => train.full;

// These three are handed other pieces, and make a piece that asks them.
const not = (part) => (train) => !part(train);
const and = (left, right) => (train) => left(train) && right(train);
const or = (left, right) => (train) => left(train) || right(train);

// The reader: a sentence in, a tree out. It never sees a train.
function read(sentence) {
  const words = sentence.match(/[()]|[^ ()]+/g) ?? [];
  words.push('the end'); // it has a space in it, so nobody can type it as a word
  return upTo('the end', words);
}

function upTo(end, words) {
  const rule = joined(words);
  const word = words.shift();
  if (word !== end) throw new Error(`cannot read: ${word}`);
  return rule;
}

function joined(words) { // "and" joins before "or" does
  let left = part(words);
  while (words[0] === 'and') {
    words.shift();
    left = and(left, part(words));
  }
  if (words[0] !== 'or') return left;
  words.shift();
  return or(left, joined(words));
}

function part(words) {
  const word = words.shift();
  switch (word) {
    case 'late': return late;
    case 'tram': return tram;
    case 'full': return full;
    case 'not': return not(part(words));
    case '(': return upTo(')', words);
    default: throw new Error(`cannot read: ${word}`);
  }
}

function facts(train) {
  const lateness = train.late > 0 ? `${train.late} min late` : 'on time';
  return `${train.id}${train.tram ? ', a tram' : ''}, ${lateness}${train.full ? ', full' : ''}`;
}

function watch(sentence, ...trains) {
  const rule = read(sentence);
  console.log(`Watch: ${sentence}`);
  for (const train of trains) {
    console.log(`${facts(train)}: ${rule(train) ? 'yes' : 'no'}`);
  }
}

const r1 = { id: 'R1', tram: false, late: 6, full: false };
const t4 = { id: 'T4', tram: true, late: 4, full: false };
const a2 = { id: 'A2', tram: false, late: 0, full: true };
watch('late and not tram', r1, t4, a2);
watch('full or (late and not tram)', a2, t4);
