// A ticket gate keeps one state and hands it everything that happens. The state answers, and names the next.

const RULES = {
  closed: {
    tap: { says: 'the gate opens', next: 'open' },
    pass: { says: 'the gate stays closed', next: 'closed' },
    fault: { says: 'out of order', next: 'out of order' },
    repair: { says: 'nothing to repair', next: 'closed' },
  },
  open: {
    tap: { says: 'already open', next: 'open' },
    pass: { says: 'the gate closes', next: 'closed' },
    fault: { says: 'out of order', next: 'out of order' },
    repair: { says: 'nothing to repair', next: 'open' },
  },
  'out of order': {
    tap: { says: 'use another gate', next: 'out of order' },
    pass: { says: 'the gate stays closed', next: 'out of order' },
    fault: { says: 'out of order', next: 'out of order' },
    repair: { says: 'the gate is closed', next: 'closed' },
  },
};

class Gate {
  state = 'closed';

  handle(event) {
    const { says, next } = RULES[this.state][event];
    console.log(`${event}: ${says}`);
    this.state = next;
  }
}

const gate = new Gate();
gate.handle('tap');
gate.handle('tap');
gate.handle('pass');
gate.handle('fault');
gate.handle('tap');
gate.handle('repair');
