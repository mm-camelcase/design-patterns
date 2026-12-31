"""Saturday's timetable is copied from the weekday one, then changed. How deep did the copy go?"""

import copy
from dataclasses import dataclass


@dataclass(slots=True)
class Row:
    time: str
    line: str


type Timetable = list[Row]


def weekday_timetable() -> Timetable:
    return [Row("06:00", "Red"), Row("06:10", "Blue"), Row("06:20", "Red")]


def main() -> None:
    weekday = weekday_timetable()
    print(f"Weekday first train: {weekday[0].time}")
    saturday = copy.copy(weekday)  # a new list, the same rows
    saturday[0].time = "07:30"
    print(f"Saturday first train: {saturday[0].time}")
    print(f"Weekday first train: {weekday[0].time}")

    weekday = weekday_timetable()  # start again
    print(f"Weekday first train: {weekday[0].time}")
    saturday = copy.deepcopy(weekday)  # a new list, new rows
    saturday[0].time = "07:30"
    print(f"Saturday first train: {saturday[0].time}")
    print(f"Weekday first train: {weekday[0].time}")


if __name__ == "__main__":
    main()
