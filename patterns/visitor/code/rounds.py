"""Three jobs on one stretch of line. Each job is written once, outside the parts, and is handed every part."""

from typing import NamedTuple


# The kinds of part. None of them knows about any job.
class Station(NamedTuple):
    name: str
    platforms: int


class Track(NamedTuple):
    km: int


class Junction(NamedTuple):
    pass


class Inspection:
    def __init__(self):
        self.total = 0

    def visit(self, part):
        match part:
            case Station(name, platforms):
                where, hours = name, 2 * platforms
            case Track(km):
                where, hours = "track", km
            case Junction():
                where, hours = "junction", 5
            case _:
                raise TypeError(f"no case for {part}")
        self.total += hours
        print(f"Inspect {where}: {hours} hours")

    def result(self):
        return f"Inspection: {self.total} hours"


class StationList:
    def __init__(self):
        self.names = []

    def visit(self, part):
        match part:
            case Station(name):
                self.names.append(name)
            case Track() | Junction():
                pass
            case _:
                raise TypeError(f"no case for {part}")

    def result(self):
        return f"Stations: {', '.join(self.names)}"


class TrackLength:  # written later
    def __init__(self):
        self.total = 0

    def visit(self, part):
        match part:
            case Track(km):
                self.total += km
            case Station() | Junction():
                pass
            case _:
                raise TypeError(f"no case for {part}")

    def result(self):
        return f"Track: {self.total} km"


line = [Station("Mill", 2), Track(2), Junction(), Track(3), Station("Harbour", 3)]
for job in Inspection(), StationList(), TrackLength():
    for part in line:
        job.visit(part)
    print(job.result())
