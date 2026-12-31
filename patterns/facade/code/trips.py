"""Planning a trip takes three services. The app asks one door, and the door asks the three."""

from itertools import pairwise
from typing import NamedTuple


class Route(NamedTuple):
    stops: list[str]
    line: str
    minutes: int


_ROUTES = {
    "Park to Harbour": Route(["Park", "Central", "Harbour"], "Red", 14),
    "Mill to Harbour": Route(["Mill", "Harbour"], "Blue", 12),
}
# The first train past the hour, then one every ten minutes.
_FIRST = {"Red from Park": 4, "Blue from Mill": 0}
# In pence: 1.00, and 1.00 more for each zone crossed.
_ZONES = {"Park": 3, "Central": 2, "Mill": 2, "Harbour": 1}


def _find_route(start: str, finish: str) -> Route:
    return _ROUTES[f"{start} to {finish}"]


def _next_train(line: str, start: str, after: int) -> int:
    return after + (_FIRST[f"{line} from {start}"] - after) % 10


def _fare(stops: list[str]) -> int:
    return 100 + 100 * sum(abs(_ZONES[a] - _ZONES[b]) for a, b in pairwise(stops))


def _clock(minutes: int) -> str:
    return f"{minutes // 60 % 24:02}:{minutes % 60:02}"


# The door.
def plan_trip(start: str, finish: str, after: int) -> str:
    route = _find_route(start, finish)
    leave = _next_train(route.line, start, after)
    fare = _fare(route.stops)
    return (f"{start} to {finish}: "
            f"leave {_clock(leave)}, "
            f"arrive {_clock(leave + route.minutes)}, "
            f"{fare // 100}.{fare % 100:02}")


def main() -> None:
    # Times are minutes after midnight.
    print(plan_trip("Park", "Harbour", 9 * 60))
    print(plan_trip("Mill", "Harbour", 9 * 60 + 5))


if __name__ == "__main__":
    main()
