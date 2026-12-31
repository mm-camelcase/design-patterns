"""Disruption: the service plan changes fast, then goes back exactly as it was.

In between, the control room holds a snapshot of the plan and never reads it.
"""

type Snapshot = tuple[int, tuple[str, ...]]


class Plan:
    def __init__(self, trains: int, stops: list[str]) -> None:
        self._trains = trains  # an hour
        self._stops = list(stops)  # in order

    def change_trains(self, trains: int) -> None:
        self._trains = trains

    def skip(self, stop: str) -> None:
        if stop in self._stops:
            self._stops.remove(stop)

    def save(self) -> Snapshot:
        return self._trains, tuple(self._stops)

    def restore(self, snapshot: Snapshot) -> None:
        self._trains, stops = snapshot
        self._stops = list(stops)

    def __str__(self) -> str:
        stops = ", ".join(self._stops)
        return f"plan: {self._trains} trains an hour, stops {stops}"


def control_room() -> None:
    plan = Plan(12, ["Park", "Central", "Mill", "Harbour"])
    print(plan)
    snapshot = plan.save()

    plan.change_trains(6)
    plan.skip("Mill")
    print(plan)

    plan.restore(snapshot)
    print(plan)


if __name__ == "__main__":
    control_room()
