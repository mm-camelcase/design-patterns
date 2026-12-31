// A planner is asked for the best way from Park to Harbour. The rule it holds decides.

record Way(String name, int minutes, int changes, boolean stepFree) {}

interface Rule {
    Way choose(List<Way> ways);
}

final Rule fastest = ways -> Collections.min(ways, Comparator.comparingInt(Way::minutes));
final Rule fewestChanges = ways -> Collections.min(ways, Comparator.comparingInt(Way::changes));
final Rule stepFree = ways -> ways.stream().filter(Way::stepFree).findFirst().orElseThrow();

class Planner {
    private final List<Way> ways;
    private String label;
    private Rule rule;

    Planner(List<Way> ways) {
        this.ways = List.copyOf(ways);
    }

    void use(String label, Rule rule) {
        this.label = label;
        this.rule = rule;
    }

    void plan() {
        var best = rule.choose(ways);
        IO.println(label + ": " + best.name() + ", " + best.minutes() + " min");
    }
}

void main() {
    var planner = new Planner(List.of(
            new Way("via Central", 14, 1, false),
            new Way("direct", 19, 0, false),
            new Way("via Mill", 24, 1, true)));

    planner.use("fastest", fastest);
    planner.plan();

    planner.use("fewest changes", fewestChanges);
    planner.plan();

    planner.use("step-free", stepFree);
    planner.plan();

    // Central is closed today: one more rule, written where it is used.
    planner.use("not via Central", ways -> ways.stream()
            .filter(way -> !way.name().equals("via Central"))
            .min(Comparator.comparingInt(Way::minutes))
            .orElseThrow());
    planner.plan();
}
