"""A ticket varies in two ways. Its kind is the rule for using it. Its carrier keeps its journeys."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Paper:
    stamps: str = ""
    name = "paper"

    def journeys(self) -> int:
        return len(self.stamps)

    def record(self) -> None:
        self.stamps += "|"


@dataclass
class Card:
    chip: int = 0
    name = "a card"

    def journeys(self) -> int:
        return self.chip

    def record(self) -> None:
        self.chip += 1


@dataclass
class Phone:
    app: list[datetime] = field(default_factory=list)
    name = "a phone"

    def journeys(self) -> int:
        return len(self.app)

    def record(self) -> None:
        self.app.append(datetime.now())


class Ticket:
    def __init__(self, kind, carrier, allows) -> None:
        self.name = f"{kind} on {carrier.name}"
        self.carrier = carrier
        self.allows = allows

    def use(self) -> None:
        if self.allows(self.carrier.journeys()):
            self.carrier.record()
            print(f"{self.name}: journey {self.carrier.journeys()}, the gate opens")
        else:
            print(f"{self.name}: used up, the gate stays shut")


def single(carrier) -> Ticket:  # one journey
    return Ticket("A single", carrier, lambda used: used == 0)


def day_pass(carrier) -> Ticket:  # any number
    return Ticket("A day pass", carrier, lambda used: True)


def main() -> None:
    ticket = single(Paper())
    ticket.use()
    ticket.use()
    ticket = day_pass(Card())
    ticket.use()
    ticket.use()
    single(Card()).use()
    day_pass(Paper()).use()
    single(Phone()).use()
    day_pass(Phone()).use()


if __name__ == "__main__":
    main()
