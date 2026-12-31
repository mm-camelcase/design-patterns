// What does a passenger pay? The rules stand in a line, and the first one that can, answers.

record Question(String passenger, String time) {}

record Answer(String rule, int pence) {}

interface Rule {
    Optional<Answer> answer(Question q); // empty means "not mine"
}

Rule child = q -> q.passenger().equals("child")
        ? Optional.of(new Answer("child", 150))
        : Optional.empty();
Rule offPeak = q -> q.time().equals("off-peak")
        ? Optional.of(new Answer("off-peak", 200))
        : Optional.empty();
Rule standard = q -> Optional.of(new Answer("standard", 300));

// The code that asks. It does not know which rule will answer.
void ask(List<Rule> line, Question q) {
    var answer = line.stream()
            .flatMap(rule -> rule.answer(q).stream())
            .findFirst().orElseThrow();
    IO.println("%s, %s: %s %d.%02d".formatted(q.passenger(), q.time(),
            answer.rule(), answer.pence() / 100, answer.pence() % 100));
}

// A rule written later.
Rule senior = q -> q.passenger().equals("senior")
        ? Optional.of(new Answer("senior", 100))
        : Optional.empty();

void main() {
    var line = new ArrayList<>(List.of(child, offPeak, standard));
    ask(line, new Question("adult", "peak"));
    ask(line, new Question("child", "off-peak"));
    ask(line, new Question("adult", "off-peak"));

    line.add(1, senior); // after child
    ask(line, new Question("senior", "peak"));
}
