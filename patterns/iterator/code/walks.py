"""A line keeps its stations to itself and hands out walkers. Each gives the next station when asked."""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Station:
    name: str
    express: bool


class Line:
    def __init__(self, *stations: Station) -> None:
        self._stations = list(stations)

    def __iter__(self) -> Iterator[Station]:
        return iter(self._stations)  # forwards

    def __reversed__(self) -> Iterator[Station]:
        return reversed(self._stations)  # backwards

    def express(self) -> Iterator[Station]:
        for station in self._stations:
            if station.express:
                yield station


# The one loop. It asks for the next station until there are no more.
def walk(label: str, stations: Iterable[Station]) -> None:
    for station in stations:
        print(f"{label}: {station.name}")


def main() -> None:
    line = Line(
        Station("Park", express=True),
        Station("Grove", express=False),
        Station("Central", express=True),
        Station("Mill", express=False),
        Station("Harbour", express=True),
    )

    walk("forwards", line)
    walk("express", line.express())

    # Two walkers on one line, each asked by hand.
    forwards = iter(line)
    backwards = reversed(line)
    print(f"two walkers: {next(forwards).name} and {next(backwards).name}")
    print(f"two walkers: {next(forwards).name} and {next(backwards).name}")


if __name__ == "__main__":
    main()
