"""Every stop goes the same way. The order is written once. A kind of train writes one step."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import final


@dataclass
class Train(ABC):
    name: str

    @final
    def stop_at(self, station: str) -> None:
        self.say(f"arrives at {station}")
        self.open_doors()
        self.say("waits 20 seconds")
        self.say("closes its doors")
        self.say("departs")

    @abstractmethod
    def open_doors(self) -> None:
        """The one step left open."""

    @final
    def say(self, what: str) -> None:
        print(self.name, what)


@dataclass
class MetroTrain(Train):
    doors: int

    def open_doors(self) -> None:
        self.say(f"opens all {self.doors} doors")


@dataclass
class Tram(Train):
    asked: int  # the door where someone pressed the button

    def open_doors(self) -> None:
        self.say(f"opens door {self.asked} only")


def main() -> None:
    MetroTrain("R1", doors=6).stop_at("Park")
    Tram("T4", asked=2).stop_at("Park")


if __name__ == "__main__":
    main()
