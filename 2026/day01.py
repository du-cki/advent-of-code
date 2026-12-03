import math
from collections import Counter

from aoc import aoc_day


def parse(puzzle_in: str) -> Counter[str]:
    a = puzzle_in.split("\n")
    return Counter(a)


@aoc_day(day=1, year=2026, part=1)
def part1(puzzle_in: str):
    c = parse(puzzle_in)

    common = c.most_common(3)
    return math.prod(int(s[0]) for s in common)


@aoc_day(day=1, year=2026, part=2)
def part2(puzzle_in: str):
    c = parse(puzzle_in)
    n = 3

    least = c.most_common()[: -n - 1 : -1]
    return math.prod(int(s[0]) for s in least)


_ = part1(), part2()
