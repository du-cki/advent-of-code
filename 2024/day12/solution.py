garden: list[list[str]] = []

with open("smaller_input.txt") as f:
    for line in f:
        garden.append(list(line.strip()))

n = len(garden)
dd = [
    (0, 1),  # up
    (1, 0),  # right
    (0, -1),  # down
    (-1, 0),  # left
]


def in_grid(a: complex):
    return 0 <= a.real < n and 0 <= a.imag < n


def search_around(*, for_: str, start: complex) -> set[complex]:
    plants = {
        start,
    }

    def inner(at: complex):
        for off_x, off_y in dd:
            tile = complex(at.real + off_x, at.imag + off_y)

            if tile in plants:
                continue

            if not in_grid(tile):
                continue

            char = garden[int(tile.imag)][int(tile.real)]
            if char == for_:
                yield tile
                yield from inner(tile)

    for plant in inner(start):
        plants.add(plant)

    return plants


def calculate_perimeter(region: set[complex]):
    perimeter = 0

    for tile in region:
        x, y = tile.real, tile.imag

        for off_x, off_y in dd:
            new_tile = complex(x + off_x, y + off_y)

            if new_tile not in region:
                perimeter += 1

    return perimeter


def calculate_sides(region: set[complex]):
    sides = 0
    corners = [
        ((-1, 1), (0, 1), (1, 0)),  # top-left corner
        ((1, 1), (0, 1), (-1, 0)),  # top-right corner
        ((-1, -1), (0, -1), (-1, 0)),  # bottom-left corner
        ((1, -1), (0, -1), (1, 0)),  # bottom-right corner
    ]

    for tile in region:
        for corner, adj_1_, adj_2_ in corners:
            adj_1, adj_2 = complex(*adj_1_), complex(*adj_2_)
            edge = tile + complex(*corner)

            if edge in region:
                continue

            if adj_1 in region and adj_2 in region:
                sides += 1

            if adj_1 not in region and adj_2 not in region:
                sides += 1

    return sides


def get_all_regions():
    regions = []

    for y, row in enumerate(garden):
        for x, col in enumerate(row):
            plant = complex(x, y)

            if any(region for region in regions if plant in region):
                continue

            region = search_around(for_=col, start=plant)
            regions.append(region)

            yield region


def calculate_tile_price(*, using_perimeter: bool = True):
    return sum(
        (calculate_perimeter(region) if using_perimeter else calculate_sides(region))
        * len(region)
        for region in get_all_regions()
    )


def part1() -> int:
    return calculate_tile_price()


def part2() -> int:
    return calculate_tile_price(using_perimeter=False)


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
