"""Every board must show the same time, so the network has one clock. Whoever asks is handed that one."""

DAY = 24 * 60


class NetworkClock:
    def __init__(self) -> None:
        self.minutes = 8 * 60  # it starts at 08:00

    def time(self) -> str:
        hours, minutes = divmod(self.minutes, 60)
        return f"{hours:02}:{minutes:02}"

    def move_on(self, minutes: int) -> None:
        self.minutes = (self.minutes + minutes) % DAY


network_clock = NetworkClock()  # the only one


class Board:
    def __init__(self, place: str) -> None:
        self.place = place
        self.clock = network_clock

    def show(self) -> None:
        print(f"{self.place} board: {self.clock.time()}")


# Nobody hands the control room the clock. It asks for it, as the boards do.
def control_room_moves_on(minutes: int) -> None:
    network_clock.move_on(minutes)


def main() -> None:
    park = Board("Park")
    park.show()
    harbour = Board("Harbour")
    harbour.show()

    control_room_moves_on(5)
    park.show()
    harbour.show()

    same = park.clock is harbour.clock
    print(f"same clock: {str(same).lower()}")


if __name__ == "__main__":
    main()
