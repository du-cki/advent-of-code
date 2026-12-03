import itertools

grid: list[list[str]] = []

with open("input.txt") as f:
    for line in f:
        grid.append(list(line.strip()))


boundary = len(grid)  # input is in a square always


def in_bounds(a: complex):
    return 0 <= a.real < boundary and 0 <= a.imag < boundary


def find_offset(a: complex, b: complex) -> tuple[complex, complex]:
    f1 = a.real - (b.real - a.real), a.imag - (b.imag - a.imag)
    f2 = b.real + (b.real - a.real), b.imag + (b.imag - a.imag)

    return complex(*f1), complex(*f2)


def check_antinodes(a: complex, b: complex):
    f1, f2 = find_offset(a, b)

    if in_bounds(f1):
        yield f1

    if in_bounds(f2):
        yield f2


def linear_antinodes(a: complex, b: complex):
    c = complex(b.real - a.real, b.imag - a.imag)

    i = 0
    while True:
        d = complex(a.real - c.real * i, a.imag - c.imag * i)
        if not in_bounds(d):
            break

        i += 1
        yield d

    i = 0
    while True:
        d = complex(b.real + c.real * i, b.imag + c.imag * i)
        if not in_bounds(d):
            break

        i += 1
        yield d


def part1() -> int:
    locs: dict[str, list[complex]] = {}

    for y, row in enumerate(grid):
        for x, col in enumerate(row):
            if col != ".":
                locs.setdefault(col, []).append(complex(x, y))

    antinodes: set[complex] = set()

    for loc in locs.values():
        for freq in itertools.combinations(loc, r=2):
            for an in check_antinodes(*freq):
                antinodes.add(an)

    return len(antinodes)


def part2() -> int:
    locs: dict[str, list[complex]] = {}

    for y, row in enumerate(grid):
        for x, col in enumerate(row):
            if col != ".":
                locs.setdefault(col, []).append(complex(x, y))

    antinodes: set[complex] = set()

    for loc in locs.values():
        for freq in itertools.combinations(loc, r=2):
            for an in linear_antinodes(*freq):
                antinodes.add(an)

    for y, row in enumerate(grid):
        for x, col in enumerate(row):
            if complex(x, y) in antinodes:
                print("#", end="")
                continue

            print(col, end="")
        print()

    return len(antinodes)


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
