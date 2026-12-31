// What does a passenger pay? The rules stand in a line, and the first one that can, answers.

// A rule takes a question and gives back an answer, or null for "not mine".
const child = (q) => q.passenger === 'child'
  ? { rule: 'child', pence: 150 }
  : null;
const offPeak = (q) => q.time === 'off-peak'
  ? { rule: 'off-peak', pence: 200 }
  : null;
const standard = () => ({ rule: 'standard', pence: 300 });

// The code that asks. It does not know which rule will answer.
function ask(line, q) {
  const answer = line.values() // one at a time
    .map((rule) => rule(q))
    .find((reply) => reply);
  const price = (answer.pence / 100).toFixed(2);
  console.log(`${q.passenger}, ${q.time}: ${answer.rule} ${price}`);
}

// A rule written later.
const senior = (q) => q.passenger === 'senior'
  ? { rule: 'senior', pence: 100 }
  : null;

const line = [child, offPeak, standard];
ask(line, { passenger: 'adult', time: 'peak' });
ask(line, { passenger: 'child', time: 'off-peak' });
ask(line, { passenger: 'adult', time: 'off-peak' });

line.splice(1, 0, senior); // after child
ask(line, { passenger: 'senior', time: 'peak' });
