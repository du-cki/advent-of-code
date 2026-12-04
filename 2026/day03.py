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

    for node_1 in nodes:
        for node_2 in nodes:
            if node_1.imag != node_2.imag:
                continue

            if node_1.real >= node_2.real:
                continue

            dist = node_2.real - node_1.real

            sides = [
                # complex(0, 0),  # top left
                # complex(dist, 0),  # top right
                complex(0, dist),  # bottom left
                complex(dist, dist),  # bottom right
            ]

            if all(node_1 + side in nodes for side in sides):
                squares += 1

    return squares


@aoc_day(day=3, year=2026, part=2)
def part2(puzzle_in: str):
    nodes = parse(puzzle_in)
    squares = 0

    for node_1 in nodes:
        for node_2 in nodes:
            if node_1 == node_2:
                continue

            diff = node_2 - node_1

            sides = [
                diff * 1j,  # bottom left
                diff + (diff * 1j),  # bottom right
            ]

            if all(node_1 + side in nodes for side in sides):
                squares += 1

    return squares // 4


_ = part1(), part2()
