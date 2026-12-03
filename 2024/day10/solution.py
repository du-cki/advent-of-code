with open("input.txt") as file:
    topographic_map = [
        list(map(int, row))
        for row in file.read().split("\n")
        if row
    ]

n = len(topographic_map)

def in_grid(loc: complex):
    return 0 <= loc.real < n and 0 <= loc.imag < n

def score(loc: complex, *, curr: int = 0):
    dd = [
        (0, 1), # up
        (1, 0), # right
        (0, -1), # down
        (-1, 0), # left
    ]

    visited = set()

    for (off_x, off_y) in dd:
        new = complex(loc.real + off_x, loc.imag + off_y)

        if not in_grid(new) or new in visited:
            continue

        visited.add(new)

        c = topographic_map[int(new.imag)][int(new.real)]
        is_adjacent = c == (curr + 1)

        if is_adjacent and c == 9: # trail end
            yield new
            continue

        if is_adjacent:
            yield from score(new, curr=curr+1)

def get_map_0s() -> list[complex]:
    return [
        complex(x, y)
        for y, row in enumerate(topographic_map) 
        for x, col in enumerate(row) if col == 0
    ]

def part1() -> int:
    locs = get_map_0s()

    return sum(
        len(set(score(loc))) 
        for loc in locs
    )


def part2() -> int:
    locs = get_map_0s()

    return sum(
        len(list(score(loc))) 
        for loc in locs
    )


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
