"""Mill's ticketing has two parts that must match: the ticket and the reader. One kit makes both."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol


class Ticket(Protocol):
    name: str


class Reader(Protocol):
    name: str

    def reads(self, ticket: Ticket) -> bool: ...


@dataclass(frozen=True)
class Kit:
    name: str
    make_ticket: Callable[[], Ticket]
    make_reader: Callable[[], Reader]


class PaperTicket:
    name = "paper ticket"


class SlotReader:
    name = "slot reader"

    def reads(self, ticket: Ticket) -> bool:
        return isinstance(ticket, PaperTicket)


# Calling a class makes an object, so a kit is two classes kept together.
PAPER_KIT = Kit("paper kit", make_ticket=PaperTicket, make_reader=SlotReader)


class Card:
    name = "card"


class TouchReader:
    name = "touch reader"

    def reads(self, ticket: Ticket) -> bool:
        return isinstance(ticket, Card)


CARD_KIT = Kit("card kit", make_ticket=Card, make_reader=TouchReader)


def set_up(station: str, kit: Kit) -> None:
    print(f"{station} is set up with the {kit.name}")
    # Names no kind of ticket or reader. It asks the kit.
    ticket = kit.make_ticket()
    print(f"The machine sells a {ticket.name}")
    reader = kit.make_reader()
    print(f"The gate gets a {reader.name}")
    if reader.reads(ticket):
        print(f"The {reader.name} reads the {ticket.name}: the gate opens")
    else:
        print(f"The {reader.name} cannot read the {ticket.name}: the gate stays shut")


def main() -> None:
    set_up("Mill", PAPER_KIT)
    set_up("Mill", CARD_KIT)


if __name__ == "__main__":
    main()
