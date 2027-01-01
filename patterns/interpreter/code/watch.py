"""Which trains to watch? Somebody types a sentence, such as: late and not tram

It is read once, into a tree of pieces. Then the tree is asked about each train.
"""

import ast
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Train:
    id: str
    tram: bool
    late: int
    full: bool

    def facts(self) -> str:
        tram = ", a tram" if self.tram else ""
        late = f"{self.late} min late" if self.late > 0 else "on time"
        full = ", full" if self.full else ""
        return f"{self.id}{tram}, {late}{full}"


# What each piece answers. Three look at the train, and three ask other pieces.
def ask(rule: ast.expr, train: Train) -> bool:
    match rule:
        case ast.Name("late"):
            return train.late > 0
        case ast.Name("tram"):
            return train.tram
        case ast.Name("full"):
            return train.full
        case ast.UnaryOp(ast.Not(), part):
            return not ask(part, train)
        case ast.BoolOp(ast.And(), parts):
            return all(ask(p, train) for p in parts)
        case ast.BoolOp(ast.Or(), parts):
            return any(ask(p, train) for p in parts)
    raise ValueError(f"cannot answer: {ast.unparse(rule)}")


# The reader. Python's own does the work. What is not in the small language is refused here.
WORDS = {"late", "tram", "full", "not", "and", "or", "(", ")"}
PIECES = ast.Name | ast.Load | ast.UnaryOp | ast.Not | ast.BoolOp | ast.And | ast.Or


def read(sentence: str) -> ast.expr:
    words = re.findall(r"[()]|[^ ()]+", sentence)
    for word in words:
        if word not in WORDS:
            raise ValueError(f"cannot read: {word}")
    rule = ast.parse(" ".join(words), mode="eval").body
    for piece in ast.walk(rule):
        if not isinstance(piece, PIECES):
            raise ValueError(f"cannot read: {ast.unparse(piece)}")
    return rule


def watch(sentence: str, *trains: Train) -> None:
    rule = read(sentence)
    print(f"Watch: {sentence}")
    for train in trains:
        print(f"{train.facts()}: {'yes' if ask(rule, train) else 'no'}")


def main() -> None:
    r1 = Train("R1", tram=False, late=6, full=False)
    t4 = Train("T4", tram=True, late=4, full=False)
    a2 = Train("A2", tram=False, late=0, full=True)
    watch("late and not tram", r1, t4, a2)
    watch("full or (late and not tram)", a2, t4)


if __name__ == "__main__":
    main()
