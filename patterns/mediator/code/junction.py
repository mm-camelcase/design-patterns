"""Two lines meet at one junction. Each train knows the control room, and no other train."""

from collections import deque


class ControlRoom:
    def __init__(self) -> None:
        self._waiting: deque[Train] = deque()
        self._holder: Train | None = None  # None while the junction is free

    def request(self, train: Train) -> bool:
        if self._holder is None:
            self._holder = train
            return True
        self._waiting.append(train)
        return False

    def release(self, train: Train) -> None:
        if train is not self._holder:
            return
        self._holder = None
        if self._waiting:
            self._holder = self._waiting.popleft()
            self._holder.go()


class Train:
    def __init__(self, name: str, control: ControlRoom) -> None:
        self._name = name
        self._control = control

    def ask(self) -> None:
        answer = "go" if self._control.request(self) else "wait"
        print(f"{self._name} asks for the junction: {answer}")

    def go(self) -> None:
        print(f"{self._name} is told: go")

    def report_clear(self) -> None:
        print(f"{self._name} is clear of the junction")
        self._control.release(self)


def main() -> None:
    control = ControlRoom()
    r1 = Train("R1", control)
    b1 = Train("B1", control)

    r1.ask()
    b1.ask()
    r1.report_clear()
    b1.report_clear()

    r2 = Train("R2", control)  # a third train
    r2.ask()


if __name__ == "__main__":
    main()
