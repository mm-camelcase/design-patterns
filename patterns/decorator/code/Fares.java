// A gate asks what a journey costs. Each extra wraps a fare, and is a fare too.

interface Fare {
    int price(); // in hundredths, so 300 is 3.00
}

record Single() implements Fare {
    public int price() {
        return 300;
    }
}

record Peak(Fare fare) implements Fare {
    public int price() {
        return fare.price() + 100;
    }
}

record Airport(Fare fare) implements Fare {
    public int price() {
        return fare.price() + 200;
    }
}

record Railcard(Fare fare) implements Fare {
    public int price() {
        return fare.price() / 2;
    }
}

// The gate asks the price and shows it.
void ask(String label, Fare fare) {
    int price = fare.price();
    IO.println("%s: %d.%02d".formatted(label, price / 100, price % 100));
}

void main() {
    Fare fare = new Single();
    ask("single", fare);

    fare = new Peak(fare);
    ask("peak", fare);

    fare = new Airport(fare);
    ask("peak, airport", fare);

    fare = new Railcard(fare);
    ask("peak, airport, railcard", fare);

    // the same parts, with the railcard inside the airport
    fare = new Airport(new Railcard(new Peak(new Single())));
    ask("peak, railcard, airport", fare);
}
