"""A journey is asked for in one call that names its parts. The parts are checked as the journey is made."""

from dataclasses import dataclass


@dataclass(frozen=True, kw_only=True, slots=True)
class Journey:
    from_: str
    to: str
    via: str | None = None
    step_free: bool = False
    after: str | None = None

    def __post_init__(self) -> None:
        if self.from_ == self.to:
            raise ValueError(f"from and to are both {self.to}")

    def __str__(self) -> str:
        via = f" via {self.via}" if self.via is not None else ""
        step_free = ", step-free" if self.step_free else ""
        after = f", after {self.after}" if self.after is not None else ""
        return f"{self.from_} to {self.to}{via}{step_free}{after}"


def main() -> None:
    journey = Journey(from_="Park", to="Harbour")
    print(journey)
    journey = Journey(
        from_="Park",
        to="Harbour",
        via="Mill",
        step_free=True,
        after="09:30",
    )
    print(journey)
    try:
        journey = Journey(from_="Park", to="Park")
        print(journey)
    except ValueError as refused:
        print(f"refused: {refused}")


if __name__ == "__main__":
    main()
