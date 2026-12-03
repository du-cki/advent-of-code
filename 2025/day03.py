from aoc import aoc_day


def joltage(puzzle_in: str, k: int):
    for battery in puzzle_in.split("\n"):
        if not battery:
            continue

        cells = list(map(int, battery))

        jolt = ""
        start = 0

        for n in range(k, 0, -1):
            end = len(cells) - n + 1
            window = cells[start:end]

            digit = max(window)
            pos = window.index(digit)

            jolt += str(digit)
            start = start + pos + 1

        yield int(jolt)


@aoc_day(day=3, year=2025, part=1)
def part1(puzzle_in: str):
    return sum(jolt for jolt in joltage(puzzle_in, k=2))


@aoc_day(day=3, year=2025, part=2)
def part2(puzzle_in: str):
    return sum(jolt for jolt in joltage(puzzle_in, k=12))


_ = part1(), part2()
