"""A board asks a slow feed for the next train, by way of a stand-in that keeps each answer."""

type Train = tuple[str, int]  # the line, and the minutes to wait


class LiveFeed:
    def __init__(self) -> None:
        self.trains = {"Park": ("Red", 3), "Harbour": ("Blue", 6)}
        self.asked = 0

    def next_train(self, station: str) -> Train:
        print(f"feed asked: {station}")
        self.asked += 1  # one more slow trip
        return self.trains[station]


class StandIn:
    def __init__(self, feed) -> None:
        self.feed = feed
        self.memory: dict[str, Train] = {}

    def next_train(self, station: str) -> Train:
        if station not in self.memory:
            self.memory[station] = self.feed.next_train(station)
        return self.memory[station]


def board(feed, station: str) -> None:
    line, minutes = feed.next_train(station)
    print(f"{station}: {line} in {minutes} min")


def main() -> None:
    live = LiveFeed()
    feed = StandIn(live)
    questions = ["Park", "Park", "Harbour"]
    for station in questions:
        board(feed, station)
    print(f"{len(questions)} questions, feed asked {live.asked} times")


if __name__ == "__main__":
    main()
