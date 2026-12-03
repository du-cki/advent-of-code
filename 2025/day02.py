import re

from aoc import aoc_day


def intervals(puzzle_in: str) -> list[tuple[int, int]]:
    return map(lambda i: map(int, i.split("-")), puzzle_in.split(","))


def solve(puzzle_in: str, pattern: re.Pattern):
    final = 0

    for lhs, rhs in intervals(puzzle_in):
        for n in range(lhs, rhs + 1):
            if pattern.fullmatch(str(n)):
                final += n

    return final


@aoc_day(day=2, year=2025, part=1)
def part1(puzzle_in: str):
    return solve(puzzle_in, re.compile(r"(\d+)\1"))


@aoc_day(day=2, year=2025, part=2)
def part2(puzzle_in: str):
    return solve(puzzle_in, re.compile(r"(\d+)\1+"))


_ = part1(), part2()
