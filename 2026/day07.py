import re
from enum import Enum

from aoc import aoc_day

PATTERN = re.compile(
    r"(?P<At>(\w+) is at (\d+),(\d+))"
    r"|(?P<From>(\w+) is ([+-]\d+),([+-]\d+) from (\w+))"
    r"|(?P<Between>(\w+) is between (\w+) and (\w+))"
)


class Type(Enum):
    At = 1  # A is at 10606,13707
    From = 2  # B is +17,-161 from A
    Between = 3  # SHOVEL is between F and C


#                       at        from                  between
type Item = tuple[Type, complex | tuple[complex, str] | tuple[str, str]]


def parse(p_in: str) -> dict[str, Item]:
    out = {}

    for line in p_in.split("\n"):
        m = PATTERN.match(line)
        if not m:
            continue

        values = [g for g in m.groups() if g is not None][1:]

        if m.lastgroup == "At":
            out[values[0]] = (Type.At, complex(int(values[1]), int(values[2])))
        elif m.lastgroup == "From":
            out[values[0]] = (
                Type.From,
                (complex(int(values[1]), int(values[2])), values[3]),
            )
        elif m.lastgroup == "Between":
            out[values[0]] = (Type.Between, (values[1], values[2]))
        else:
            raise NotImplementedError

    return out


def trace(f: str, loc: dict[str, Item]) -> complex:
    def inner(i):
        t = i[0]

        if t == Type.At:
            return i[1]

        if t == Type.From:
            return i[1][0] + inner(loc[i[1][1]])

        if t == Type.Between:
            return (inner(loc[i[1][0]]) + inner(loc[i[1][1]])) / 2

        raise NotImplementedError

    return inner(loc[f])


@aoc_day(day=7, year=2026, part=1)
def part1(puzzle_in: str):
    a = trace("SHOVEL", parse(puzzle_in))
    return f"{int(a.real)},{int(a.imag)}"


@aoc_day(day=7, year=2026, part=2, sample=True)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
