from collections import deque
from math import prod

from aoc import aoc_day


def compute(maze: str) -> int:
    rows = maze.split("\n")

    robots = {
        complex(x, y)
        for y, cols in enumerate(rows)
        for x, char in enumerate(cols)
        if char == "@"
    }

    def walk(start: complex):
        queue = deque([(start, 0)])
        visited = {start}
        dd = [
            complex(0, 1),  # up
            complex(1, 0),  # right
            complex(0, -1),  # down
            complex(-1, 0),  # left
        ]

        while queue:
            cur, step = queue.popleft()

            x, y = int(cur.real), int(cur.imag)
            if rows[y][x] == "S":
                return step

            for d in dd:
                new = cur + d

                nx, ny = int(new.real), int(new.imag)
                if rows[ny][nx] in (".", "S") and new not in visited:
                    visited.add(new)
                    queue.append((new, step + 1))

        return 0

    return sum(walk(robot) for robot in robots)


@aoc_day(day=10, year=2026, part=1)
def part1(puzzle_in: str):
    mazes = puzzle_in.split("\n\n")
    return prod(compute(maze) for maze in mazes)


@aoc_day(day=10, year=2026, part=2, sample=True)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
