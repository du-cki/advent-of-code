from aoc import aoc_day


def parse(puzzle_in: str) -> tuple[int, int]:
    return [
        (int(c[0]), int(c[1]))
        for line in puzzle_in.split("\n")
        if (c := line.split(","))
    ]


@aoc_day(day=9, year=2025, part=1)
def part1(puzzle_in: str):
    points = parse(puzzle_in)

    n = len(points)
    max_area = 0

    for i in range(n):
        for j in range(i + 1, n):
            x1, y1 = points[i]
            x2, y2 = points[j]

            width = abs(x1 - x2) + 1
            height = abs(y1 - y2) + 1

            area = width * height
            if area > max_area:
                max_area = area

    return max_area


@aoc_day(day=9, year=2025, part=2, sample=True)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
