from bisect import bisect_right

from aoc import aoc_day


def parse_intervals(intervals: str) -> set[int]:
    intervals = sorted(
        (int(s[0]), int(s[1])) for r in intervals.split() if (s := r.split("-"))
    )

    merged = []
    for a, b in intervals:
        if not merged or a > merged[-1][1] + 1:
            merged.append([a, b])
        else:
            merged[-1][1] = max(merged[-1][1], b)

    return merged


@aoc_day(day=5, year=2025, part=1)
def part1(puzzle_in: str):
    ingr_intervals, ingr_ids = puzzle_in.split("\n\n")

    intervals = parse_intervals(ingr_intervals.strip())
    ids = ingr_ids.strip().split("\n")

    starts = [a for a, _ in intervals]

    def in_range(x: int):
        i = bisect_right(starts, x) - 1
        return i >= 0 and starts[i] <= x <= intervals[i][1]

    return len([x for x in ids if in_range(int(x))])


@aoc_day(day=5, year=2025, part=2)
def part2(puzzle_in: str):
    ingr_intervals, ingr_ids = puzzle_in.split("\n\n")

    intervals = parse_intervals(ingr_intervals.strip())
    ids = ingr_ids.strip().split("\n")

    return sum(b - a + 1 for a, b in intervals)


_ = part1(), part2()
