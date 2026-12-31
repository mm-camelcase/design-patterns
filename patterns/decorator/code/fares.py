"""A gate asks what a journey costs. Each extra wraps a fare, and is a fare too."""

from collections.abc import Callable

# A fare is a function. Call it for the price in hundredths, so 300 is 3.00.
type Fare = Callable[[], int]


def single() -> int:
    return 300


def peak(fare: Fare) -> Fare:
    return lambda: fare() + 100


def airport(fare: Fare) -> Fare:
    return lambda: fare() + 200


def railcard(fare: Fare) -> Fare:
    return lambda: fare() // 2


def ask(label: str, fare: Fare) -> None:
    """The gate asks the price and shows it."""
    print(f"{label}: {fare() / 100:.2f}")


def main() -> None:
    fare: Fare = single
    ask("single", fare)

    fare = peak(fare)
    ask("peak", fare)

    fare = airport(fare)
    ask("peak, airport", fare)

    fare = railcard(fare)
    ask("peak, airport, railcard", fare)

    # the same parts, with the railcard inside the airport
    fare = airport(railcard(peak(single)))
    ask("peak, railcard, airport", fare)


if __name__ == "__main__":
    main()
