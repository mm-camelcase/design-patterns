// Mill's ticketing has two parts that must match: the ticket and the reader. One kit makes both.

interface Ticket {
    String name();
}

interface Reader {
    String name();
    boolean reads(Ticket ticket);
}

interface Kit {
    String name();
    Ticket makeTicket();
    Reader makeReader();
}

class PaperTicket implements Ticket {
    public String name() { return "paper ticket"; }
}

class SlotReader implements Reader {
    public String name() { return "slot reader"; }
    public boolean reads(Ticket ticket) { return ticket instanceof PaperTicket; }
}

class PaperKit implements Kit {
    public String name() { return "paper kit"; }
    public Ticket makeTicket() { return new PaperTicket(); }
    public Reader makeReader() { return new SlotReader(); }
}

class Card implements Ticket {
    public String name() { return "card"; }
}

class TouchReader implements Reader {
    public String name() { return "touch reader"; }
    public boolean reads(Ticket ticket) { return ticket instanceof Card; }
}

class CardKit implements Kit {
    public String name() { return "card kit"; }
    public Ticket makeTicket() { return new Card(); }
    public Reader makeReader() { return new TouchReader(); }
}

void setUp(String station, Kit kit) {
    IO.println(station + " is set up with the " + kit.name());
    // Names no kind of ticket or reader. It asks the kit.
    Ticket ticket = kit.makeTicket();
    IO.println("The machine sells a " + ticket.name());
    Reader reader = kit.makeReader();
    IO.println("The gate gets a " + reader.name());
    if (reader.reads(ticket)) {
        IO.println("The " + reader.name() + " reads the " + ticket.name() + ": the gate opens");
    } else {
        IO.println("The " + reader.name() + " cannot read the " + ticket.name() + ": the gate stays shut");
    }
}

void main() {
    setUp("Mill", new PaperKit());
    setUp("Mill", new CardKit());
}
