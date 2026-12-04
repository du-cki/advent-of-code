import itertools

from aoc import aoc_day


def parse(puzzle_in: str) -> set[complex]:
    return {
        complex(x, y)
        for y, line in enumerate(puzzle_in.split("\n"))
        for x, c in enumerate(line)
        if c == "#"
    }


@aoc_day(day=3, year=2026, part=1)
def part1(puzzle_in: str):
    nodes = parse(puzzle_in)
    squares = 0

    for node_1, node_2 in itertools.permutations(nodes, 2):
        diff = node_2 - node_1

        if diff.real != 0 and diff.imag != 0:
            continue

        if (node_1 + diff * 1j in nodes) and (node_2 + diff * 1j in nodes):
            squares += 1

    return squares // 4


@aoc_day(day=3, year=2026, part=2)
def part2(puzzle_in: str):
    nodes = parse(puzzle_in)
    squares = 0

    for node_1, node_2 in itertools.permutations(nodes, 2):
        diff = node_2 - node_1

        if (node_1 + diff * 1j in nodes) and (node_2 + diff * 1j in nodes):
            squares += 1

    return squares // 4


_ = part1(), part2()
