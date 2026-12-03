from aoc import aoc_day


def moves(puzzle_in: str):
    for line in puzzle_in.split("\n"):
        if not line:
            continue

        line = line.strip()

        if line[:1] == "R":
            move = int(line[1:])
        else:  # L
            move = -int(line[1:])

        yield move


@aoc_day(day=1, year=2025, part=1)
def part1(puzzle_in: str):
    sol = 0
    dial = 50

    for move in moves(puzzle_in):
        dial = (dial + move) % 100
        sol += 1 if dial == 0 else 0

    return sol


@aoc_day(day=1, year=2025, part=2)
def part2(puzzle_in: str):
    sol = 0
    dial = 50

    for move in moves(puzzle_in):
        if move > 0:  # R
            dist = (100 - dial) % 100 or 100
            if move >= dist:
                sol += 1 + (move - dist) // 100
        else:  # L
            mv = -move
            dist = dial or 100
            if mv >= dist:
                sol += 1 + (mv - dist) // 100

        dial = (dial + move) % 100

    return sol


_ = part1(), part2()
