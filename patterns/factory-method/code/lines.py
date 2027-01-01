"""Adding a train goes the same way on every line. Only the making differs, and each line is given it."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import ClassVar


@dataclass(frozen=True)
class Train:
    name: str
    kind: ClassVar[str]
    doors: ClassVar[int]


class MetroTrain(Train):
    kind = "a metro train"
    doors = 6


class Tram(Train):
    kind = "a tram"
    doors = 3


@dataclass(frozen=True)
class Line:
    name: str
    make_train: Callable[[str], Train]

    def add_train(self, train_name: str) -> None:
        print(f"{self.name} line needs a train")
        # Names no kind of train. It asks the line.
        train = self.make_train(train_name)
        print(f"{train.name} is {train.kind}")
        print(f"{train.name}: {train.doors} doors checked")
        print(f"{train.name} enters service on the {self.name} line")


def main() -> None:
    # Calling a class makes an object, so the class itself is the making.
    amber = Line("Amber", make_train=MetroTrain)
    green = Line("Green", make_train=Tram)
    amber.add_train("A2")
    green.add_train("T5")


if __name__ == "__main__":
    main()
