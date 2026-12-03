matrix: list[list[int]] = []

with open("input.txt") as f:
    for line in f:
        codes = line.split()
        matrix.append(list(map(int, codes)))


def is_monotonic_in_range(row: list[int], lower: int, upper: int) -> bool:
    return all(  # increasing
        b > a and lower <= (b - a) <= upper for (a, b) in zip(row, row[1:])
    ) or all(  # decreasing
        b < a and lower <= (a - b) <= upper for a, b in zip(row, row[1:])
    )


def is_monotonic_and_tolerant(row: list[int], lower: int, upper: int) -> bool:
    if is_monotonic_in_range(row, lower, upper):
        return True

    for i in range(len(row)):
        m = row[:i] + row[i + 1 :]
        if is_monotonic_in_range(m, lower, upper):
            return True

    return False


def part1() -> int:
    return sum(is_monotonic_in_range(row, 1, 3) for row in matrix)


def part2() -> int:
    return sum(is_monotonic_and_tolerant(row, 1, 3) for row in matrix)


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
