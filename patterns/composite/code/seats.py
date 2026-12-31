"""How many seats? A car, a unit and a train all take the same question."""

from dataclasses import dataclass


@dataclass
class Car:
    name: str
    seats: int


# A unit is a group of cars. A train is a group of units.
@dataclass
class Group:
    name: str
    parts: list[Car | Group]

    @property
    def seats(self) -> int:
        return sum(part.seats for part in self.parts)


def ask(part: Car | Group) -> None:
    print(f"{part.name}: {part.seats} seats")


def main() -> None:
    car_a1 = Car("car A1", 40)
    unit_a = Group("unit A", [car_a1, Car("car A2", 56), Car("car A3", 40)])
    unit_b = Group("unit B", [Car("car B1", 40), Car("car B2", 56)])
    train = Group("train", [unit_a, unit_b])

    ask(car_a1)
    ask(unit_a)
    ask(train)

    unit_b.parts.append(Car("car B3", 40))
    ask(train)


if __name__ == "__main__":
    main()
