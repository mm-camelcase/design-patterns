"""What does a passenger pay? The rules stand in a line, and the first one that can, answers."""

from collections.abc import Callable
from typing import NamedTuple


class Question(NamedTuple):
    passenger: str
    time: str


class Answer(NamedTuple):
    rule: str
    pence: int


type Rule = Callable[[Question], Answer | None]  # None means "not mine"


def child(q: Question) -> Answer | None:
    if q.passenger == "child":
        return Answer("child", 150)
    return None


def off_peak(q: Question) -> Answer | None:
    if q.time == "off-peak":
        return Answer("off-peak", 200)
    return None


def standard(q: Question) -> Answer | None:
    return Answer("standard", 300)


def ask(line: list[Rule], q: Question) -> None:
    """The code that asks, one rule at a time. It does not know which will answer."""
    replies = (rule(q) for rule in line)
    answer = next(r for r in replies if r)
    print(f"{q.passenger}, {q.time}: {answer.rule} {answer.pence / 100:.2f}")


# A rule written later.
def senior(q: Question) -> Answer | None:
    if q.passenger == "senior":
        return Answer("senior", 100)
    return None


def main() -> None:
    line: list[Rule] = [child, off_peak, standard]
    ask(line, Question("adult", "peak"))
    ask(line, Question("child", "off-peak"))
    ask(line, Question("adult", "off-peak"))

    line.insert(1, senior)  # after child
    ask(line, Question("senior", "peak"))


if __name__ == "__main__":
    main()
