"""A ticket gate keeps one state and hands it everything that happens. The state answers, and names the next."""

# For each state: what it answers when something happens, and the state to hold next.
RULES = {
    "closed": {
        "tap": ("the gate opens", "open"),
        "pass": ("the gate stays closed", "closed"),
        "fault": ("out of order", "out of order"),
        "repair": ("nothing to repair", "closed"),
    },
    "open": {
        "tap": ("already open", "open"),
        "pass": ("the gate closes", "closed"),
        "fault": ("out of order", "out of order"),
        "repair": ("nothing to repair", "open"),
    },
    "out of order": {
        "tap": ("use another gate", "out of order"),
        "pass": ("the gate stays closed", "out of order"),
        "fault": ("out of order", "out of order"),
        "repair": ("the gate is closed", "closed"),
    },
}


class Gate:
    def __init__(self) -> None:
        self.state = "closed"

    def handle(self, event: str) -> None:
        says, self.state = RULES[self.state][event]
        print(f"{event}: {says}")


def main() -> None:
    gate = Gate()
    gate.handle("tap")
    gate.handle("tap")
    gate.handle("pass")
    gate.handle("fault")
    gate.handle("tap")
    gate.handle("repair")


if __name__ == "__main__":
    main()
