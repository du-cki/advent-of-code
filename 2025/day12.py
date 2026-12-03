from functools import lru_cache
from collections import Counter

from aoc import aoc_day


def normalize(coords: set[complex]) -> frozenset[complex]:
    if not coords:
        return frozenset()

    min_x = min(c.real for c in coords)
    min_y = min(c.imag for c in coords)

    offset = complex(min_x, min_y)
    return frozenset(c - offset for c in coords)


def get_variations(base_coords: set[complex]) -> list[frozenset[complex]]:
    variations = set()
    current = base_coords

    i_rot = complex(0, 1)

    for _ in range(4):
        variations.add(normalize(current))

        flipped = {complex(-c.real, c.imag) for c in current}
        variations.add(normalize(flipped))

        current = {c * i_rot for c in current}

    return list(variations)


def parse(puzzle_in: str):
    n = puzzle_in.split("\n\n")

    shapes_block = n[:6]

    parsed_shapes = {}
    for shape_block in shapes_block:
        lines = shape_block.split("\n")
        shape_id = int(lines[0].strip(":"))

        coords = {
            complex(x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char == "#"
        }

        parsed_shapes[shape_id] = get_variations(coords)

    query_block = n[-1]

    parsed_queries = []
    for line in query_block.split("\n"):
        if not line.strip():
            continue

        d, s = line.split(": ")
        w, h = d.split("x")

        counts = map(int, s.split())

        item_ids = []
        for s_id, count in enumerate(counts):
            item_ids.extend([s_id] * count)

        parsed_queries.append(((int(w), int(h)), item_ids))

    return parsed_shapes, parsed_queries


@aoc_day(day=12, year=2025, part=1, sample=True)
def part1(puzzle_in: str): ...


@aoc_day(day=12, year=2025, part=2, sample=True)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
