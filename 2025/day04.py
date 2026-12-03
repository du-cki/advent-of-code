from aoc import aoc_day


def paper_rolls(puzzle_in: str) -> set[complex]:
    return {
        complex(x, y)
        for y, line in enumerate(puzzle_in.split("\n"))
        for x, item in enumerate(line)
        if item == "@"
    }


def solve(rolls: set[complex]):
    for roll in rolls:
        n = 0

        for dy in [-1, 0, 1]:
            if n > 4:
                break

            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:  # origin
                    continue

                new = roll + complex(dx, dy)
                if new in rolls:
                    n += 1

        if n < 4:
            yield roll


@aoc_day(day=4, year=2025, part=1)
def part1(puzzle_in: str):
    return len(set(solve(paper_rolls(puzzle_in))))


@aoc_day(day=4, year=2025, part=2)
def part2(puzzle_in: str):
    count = 0
    rolls = paper_rolls(puzzle_in)

    while True:
        sol = set(solve(rolls))
        if not sol:
            break

        count += len(sol)
        rolls.difference_update(sol)

    return count


_ = part1(), part2()
