"""A day's 20,000 timetable rows, built twice. First each row makes its own station and line.
Then the rows ask a pool, which makes each one once and hands it back to every row that asks."""

from collections.abc import Callable
from functools import cache
from typing import NamedTuple


class Station(NamedTuple):
    name: str
    platforms: int = 2


class Line(NamedTuple):
    name: str
    cars: int = 8


class Row(NamedTuple):
    time: str
    station: Station
    line: Line

    def __str__(self) -> str:
        return f"{self.time} {self.station.name} {self.line.name}"


LINES = ["Red", "Blue", "Green", "Amber", "Purple", "Grey"]


def build(station: Callable[[str], Station], line: Callable[[str], Line]) -> list[Row]:
    return [
        Row(
            time=f"{5 + i % 1140 // 60:02}:{i % 60:02}",
            station=station(f"S{i % 40 + 1:02}"),
            line=line(LINES[i % 6]),
        )
        for i in range(20_000)
    ]


def objects(rows: list[Row]) -> int:
    """The very same object counts once."""
    return len({id(part) for row in rows for part in (row.station, row.line)})


def main() -> None:
    plain = build(Station, Line)
    print(f"plain: {len(plain)} rows, {objects(plain)} station and line objects")

    rows = build(cache(Station), cache(Line))
    print(f"shared: {len(rows)} rows, {objects(rows)} station and line objects")

    print(f"row 6: {rows[6]}")
    same = rows[0].line is rows[6].line
    print(f"rows 0 and 6 share one Red: {str(same).lower()}")


if __name__ == "__main__":
    main()
