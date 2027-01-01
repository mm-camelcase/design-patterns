// Which trains to watch? Somebody types a sentence, such as: late and not tram
// It is read once, into a tree of pieces. Then the tree is asked about each train.

record Train(String id, boolean tram, int late, boolean full) {}

// The pieces, one for each word. Three look at the train, and three ask other pieces.
sealed interface Rule {}
enum Look implements Rule { LATE, TRAM, FULL }
record Not(Rule part) implements Rule {}
record And(Rule left, Rule right) implements Rule {}
record Or(Rule left, Rule right) implements Rule {}

boolean ask(Rule rule, Train train) {
    return switch (rule) {
        case Look.LATE -> train.late() > 0;
        case Look.TRAM -> train.tram();
        case Look.FULL -> train.full();
        case Not(var part) -> !ask(part, train);
        case And(var left, var right) -> ask(left, train) && ask(right, train);
        case Or(var left, var right) -> ask(left, train) || ask(right, train);
    };
}

// The reader: a sentence in, a tree out. It never sees a train.
Rule read(String sentence) {
    var words = new ArrayDeque<>(new Scanner(sentence).findAll("[()]|[^ ()]+").map(MatchResult::group).toList());
    words.add("the end"); // it has a space in it, so nobody can type it as a word
    return upTo("the end", words);
}

Rule upTo(String end, Deque<String> words) {
    Rule rule = joined(words);
    String word = words.remove();
    if (!word.equals(end)) throw new IllegalArgumentException("cannot read: " + word);
    return rule;
}

Rule joined(Deque<String> words) { // "and" joins before "or" does
    Rule left = part(words);
    while (words.peek().equals("and")) {
        words.remove();
        left = new And(left, part(words));
    }
    if (!words.peek().equals("or")) return left;
    words.remove();
    return new Or(left, joined(words));
}

Rule part(Deque<String> words) {
    String word = words.remove();
    return switch (word) {
        case "late" -> Look.LATE;
        case "tram" -> Look.TRAM;
        case "full" -> Look.FULL;
        case "not" -> new Not(part(words));
        case "(" -> upTo(")", words);
        default -> throw new IllegalArgumentException("cannot read: " + word);
    };
}

void watch(String sentence, Train... trains) {
    Rule rule = read(sentence);
    IO.println("Watch: " + sentence);
    for (Train train : trains) {
        String facts = train.id() + (train.tram() ? ", a tram" : "")
                + (train.late() > 0 ? ", " + train.late() + " min late" : ", on time")
                + (train.full() ? ", full" : "");
        IO.println(facts + ": " + (ask(rule, train) ? "yes" : "no"));
    }
}

void main() {
    var r1 = new Train("R1", false, 6, false);
    var t4 = new Train("T4", true, 4, false);
    var a2 = new Train("A2", false, 0, true);
    watch("late and not tram", r1, t4, a2);
    watch("full or (late and not tram)", a2, t4);
}
