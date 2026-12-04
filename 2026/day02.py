from collections import Counter

from aoc import aoc_day


@aoc_day(day=2, year=2026, part=1)
def part1(puzzle_in: str):
    path = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    n = len(path)

    total_dist = 0

    curr = path["r"]

    for c in puzzle_in:
        target = path[c]

        total_dist += ((target - curr + n) % n) or n
        curr = target

    return total_dist


@aoc_day(day=2, year=2026, part=2)
def part2(puzzle_in: str):
    path = "roygbv"
    n = len(path)

    c = Counter(puzzle_in)

    total_dist = 0
    curr = 0

    while c.total() > 0:
        for dist in range(n, 0, -1):
            target_in = (curr + dist) % n
            target_color = path[target_in]

            if c[target_color] > 0:
                c[target_color] -= 1
                total_dist += dist
                curr = target_in
                break

    return total_dist


_ = part1(), part2()
