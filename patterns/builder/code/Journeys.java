// A journey is asked for one named part at a time. The last step checks the parts, then makes the journey.

record Journey(String from, String to, String via, boolean stepFree, String after) {
    Journey {
        if (from == null || to == null) throw new IllegalArgumentException("from and to must both be given");
        if (from.equals(to)) throw new IllegalArgumentException("from and to are both " + from);
    }

    @Override
    public String toString() {
        return from + " to " + to
                + (via == null ? "" : " via " + via)
                + (stepFree ? ", step-free" : "")
                + (after == null ? "" : ", after " + after);
    }
}

class JourneyBuilder {
    private String from, to; // must be given
    private String via, after; // none, any time
    private boolean stepFree; // no, unless given

    JourneyBuilder from(String from) { this.from = from; return this; }
    JourneyBuilder to(String to) { this.to = to; return this; }
    JourneyBuilder via(String via) { this.via = via; return this; }
    JourneyBuilder stepFree(boolean stepFree) { this.stepFree = stepFree; return this; }
    JourneyBuilder after(String after) { this.after = after; return this; }

    Journey build() {
        return new Journey(from, to, via, stepFree, after);
    }
}

void main() {
    IO.println(new JourneyBuilder()
            .from("Park")
            .to("Harbour")
            .build());
    IO.println(new JourneyBuilder()
            .from("Park")
            .to("Harbour")
            .via("Mill")
            .stepFree(true)
            .after("09:30")
            .build());
    try {
        IO.println(new JourneyBuilder()
                .from("Park")
                .to("Park")
                .build());
    } catch (IllegalArgumentException refused) {
        IO.println("refused: " + refused.getMessage());
    }
}
