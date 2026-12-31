"""A train arrives at a station. Whoever asked to be told, is told."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Arrival:
    line: str
    station: str
    time: str


type Listener = Callable[[Arrival], None]


class Station:
    def __init__(self, name: str) -> None:
        self.name = name
        self._listeners: list[Listener] = []

    def subscribe(self, listener: Listener) -> None:
        self._listeners.append(listener)

    def unsubscribe(self, listener: Listener) -> None:
        self._listeners.remove(listener)

    def arrive(self, line: str, time: str) -> None:
        print(f"{self.name}: {line} train in at {time}")
        arrival = Arrival(line, self.name, time)
        for listener in tuple(self._listeners):
            listener(arrival)


class DepartureBoard:
    def show(self, arrival: Arrival) -> None:
        print(f"  board: {arrival.line} train at {arrival.station}, {arrival.time}")


class ControlRoom:
    def log(self, arrival: Arrival) -> None:
        print(f"  control: {arrival.line} at {arrival.station} logged")


class Timetable:
    def tick(self, arrival: Arrival) -> None:
        print(f"  timetable: {arrival.time} {arrival.line} ticked")


def main() -> None:
    park = Station("Park")
    board = DepartureBoard()
    control = ControlRoom()
    timetable = Timetable()

    park.subscribe(board.show)
    park.subscribe(control.log)
    park.subscribe(timetable.tick)
    park.arrive("Red", "09:14")

    park.unsubscribe(board.show)  # the board is switched off for repair
    park.arrive("Blue", "09:20")


if __name__ == "__main__":
    main()
