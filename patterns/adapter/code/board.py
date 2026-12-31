"""The departure board shows the next arrival from any feed that answers in its terms.

The bus company's feed answers in other terms, so an adapter goes between them.
"""

from collections.abc import Callable
from typing import NamedTuple


class Arrival(NamedTuple):
    line: str
    minutes: int


def show_on_board(next_arrival: Callable[[], Arrival]) -> None:
    arrival = next_arrival()
    print(f"{arrival.line}: {arrival.minutes} min")


def train_feed() -> Arrival:
    return Arrival("Red", 3)


# The bus company's code, not ours to change.
class BusDue(NamedTuple):
    route: int
    seconds: int


class BusFeed:
    def __init__(self) -> None:
        self._due = [BusDue(42, 240), BusDue(7, 150)]

    def next_bus_due(self) -> BusDue:
        return self._due.pop(0)


# Ours again.
def bus_adapter(bus_feed: BusFeed) -> Callable[[], Arrival]:
    def next_arrival() -> Arrival:
        bus = bus_feed.next_bus_due()
        minutes = -(-bus.seconds // 60)  # rounded up
        return Arrival(f"Bus {bus.route}", minutes)

    return next_arrival


def main() -> None:
    show_on_board(train_feed)

    bus_feed = BusFeed()
    buses = bus_adapter(bus_feed)
    show_on_board(buses)
    show_on_board(buses)


if __name__ == "__main__":
    main()
