// A ticket gate keeps one state and hands it everything that happens. The state answers, and names the next.

record Answer(String says, State next) {}

enum State {
    CLOSED {
        Answer tap() { return new Answer("the gate opens", OPEN); }
        Answer pass() { return new Answer("the gate stays closed", CLOSED); }
        Answer fault() { return new Answer("out of order", OUT_OF_ORDER); }
        Answer repair() { return new Answer("nothing to repair", CLOSED); }
    },
    OPEN {
        Answer tap() { return new Answer("already open", OPEN); }
        Answer pass() { return new Answer("the gate closes", CLOSED); }
        Answer fault() { return new Answer("out of order", OUT_OF_ORDER); }
        Answer repair() { return new Answer("nothing to repair", OPEN); }
    },
    OUT_OF_ORDER {
        Answer tap() { return new Answer("use another gate", OUT_OF_ORDER); }
        Answer pass() { return new Answer("the gate stays closed", OUT_OF_ORDER); }
        Answer fault() { return new Answer("out of order", OUT_OF_ORDER); }
        Answer repair() { return new Answer("the gate is closed", CLOSED); }
    };

    abstract Answer tap();
    abstract Answer pass();
    abstract Answer fault();
    abstract Answer repair();
}

class Gate {
    private State state = State.CLOSED;

    void tap() { act("tap", state.tap()); }
    void pass() { act("pass", state.pass()); }
    void fault() { act("fault", state.fault()); }
    void repair() { act("repair", state.repair()); }

    private void act(String event, Answer answer) {
        IO.println(event + ": " + answer.says());
        state = answer.next();
    }
}

void main() {
    var gate = new Gate();
    gate.tap();
    gate.tap();
    gate.pass();
    gate.fault();
    gate.tap();
    gate.repair();
}
