"""The control room gives two orders, then takes them back, newest first. It never looks inside one."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Order:
    name: str
    run: Callable[[], str]
    undo: Callable[[], str]


class ControlRoom:
    def __init__(self) -> None:
        self.log: list[Order] = []

    def run(self, order: Order) -> None:
        print(f"{order.name}: {order.run()}")
        self.log.append(order)

    def undo(self) -> None:
        order = self.log.pop()
        print(f"undo: {order.undo()}")


class RedLine:
    def __init__(self) -> None:
        self.stations = ["Park", "Central", "Mill", "Harbour"]
        self.skipped: set[str] = set()
        self.r1 = "running"

    def hold(self) -> str:
        self.r1 = "held"
        return f"R1 is {self.r1}"

    def release(self) -> str:
        self.r1 = "running"
        return f"R1 is {self.r1}"

    def skip(self, station: str) -> str:
        self.skipped.add(station)
        return self.stops()

    def restore(self, station: str) -> str:
        self.skipped.discard(station)
        return self.stops()

    def stops(self) -> str:
        return "stops are " + ", ".join(s for s in self.stations if s not in self.skipped)


def main() -> None:
    line = RedLine()
    control_room = ControlRoom()

    hold = Order("hold R1 at Park", run=line.hold, undo=line.release)
    control_room.run(hold)

    skip = Order(
        "skip Mill",
        run=lambda: line.skip("Mill"),
        undo=lambda: line.restore("Mill"),
    )
    control_room.run(skip)

    control_room.undo()
    control_room.undo()


if __name__ == "__main__":
    main()
