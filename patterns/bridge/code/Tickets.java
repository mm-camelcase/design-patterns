// A ticket varies in two ways. Its kind is the rule for using it. Its carrier keeps its journeys.
// Each kind is written once and each carrier is written once. A ticket joins one to the other.

interface Carrier {
    String name();
    int journeys();
    void record();
}

class Paper implements Carrier {
    private String stamps = "";
    public String name() { return "paper"; }
    public int journeys() { return stamps.length(); }
    public void record() { stamps += "|"; }
}

class Card implements Carrier {
    private int chip = 0;
    public String name() { return "a card"; }
    public int journeys() { return chip; }
    public void record() { chip += 1; }
}

class Phone implements Carrier {
    private final List<Instant> app = new ArrayList<>();
    public String name() { return "a phone"; }
    public int journeys() { return app.size(); }
    public void record() { app.add(Instant.now()); }
}

abstract class Ticket {
    private final String name;
    private final Carrier carrier;

    Ticket(String kind, Carrier carrier) {
        this.name = kind + " on " + carrier.name();
        this.carrier = carrier;
    }

    abstract boolean allows(int used);

    void use() {
        if (allows(carrier.journeys())) {
            carrier.record();
            IO.println(name + ": journey " + carrier.journeys() + ", the gate opens");
        } else {
            IO.println(name + ": used up, the gate stays shut");
        }
    }
}

class Single extends Ticket { // one journey
    Single(Carrier carrier) { super("A single", carrier); }
    boolean allows(int used) { return used == 0; }
}

class DayPass extends Ticket { // any number
    DayPass(Carrier carrier) { super("A day pass", carrier); }
    boolean allows(int used) { return true; }
}

void main() {
    Ticket single = new Single(new Paper());
    single.use();
    single.use();
    Ticket dayPass = new DayPass(new Card());
    dayPass.use();
    dayPass.use();
    new Single(new Card()).use();
    new DayPass(new Paper()).use();
    new Single(new Phone()).use();
    new DayPass(new Phone()).use();
}
