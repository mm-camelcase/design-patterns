"""A planner is asked for the best way from Park to Harbour. The rule it holds decides."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Way:
    name: str
    minutes: int
    changes: int
    step_free: bool


type Rule = Callable[[list[Way]], Way]


def fastest(ways: list[Way]) -> Way:
    return min(ways, key=lambda way: way.minutes)


def fewest_changes(ways: list[Way]) -> Way:
    return min(ways, key=lambda way: way.changes)


def step_free(ways: list[Way]) -> Way:
    return next(way for way in ways if way.step_free)


class Planner:
    label: str
    rule: Rule

    def __init__(self, ways: list[Way]) -> None:
        self.ways = ways

    def use(self, label: str, rule: Rule) -> None:
        self.label = label
        self.rule = rule

    def plan(self) -> None:
        best = self.rule(self.ways)
        print(f"{self.label}: {best.name}, {best.minutes} min")


def main() -> None:
    planner = Planner([
        Way("via Central", minutes=14, changes=1, step_free=False),
        Way("direct", minutes=19, changes=0, step_free=False),
        Way("via Mill", minutes=24, changes=1, step_free=True),
    ])

    planner.use("fastest", fastest)
    planner.plan()

    planner.use("fewest changes", fewest_changes)
    planner.plan()

    planner.use("step-free", step_free)
    planner.plan()

    # Central is closed today: one more rule, written where it is used.
    planner.use("not via Central", lambda ways: min(
        (way for way in ways if way.name != "via Central"),
        key=lambda way: way.minutes,
    ))
    planner.plan()


if __name__ == "__main__":
    main()
