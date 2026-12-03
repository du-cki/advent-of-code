from aoc import aoc_day


class Map:
    def __init__(self, puzzle_in: str):
        self.cursor = puzzle_in.index("S") + 0j

        self.splitters = self.find_splitters(puzzle_in)
        self.bounds = self.find_bounds(puzzle_in)

        self.visited = set()

    def find_splitters(self, puzzle_in: str) -> set[complex]:
        return {
            complex(x, y)
            for y, line in enumerate(puzzle_in.split("\n"))
            for x, letter in enumerate(line)
            if letter == "^"
        }

    def find_bounds(self, puzzle_in: str) -> complex:
        rows = puzzle_in.split("\n")
        ncols = len(rows[0])

        return complex(ncols - 1, len(rows) - 1)

    def is_out_of_bounds(self, pos: complex) -> bool:
        return (0 <= pos.imag <= self.bounds.imag) and (
            0 <= pos.real <= self.bounds.real
        )

    def successors(self, pos: complex, *, memo: bool = False) -> list[complex]:
        n = pos + (0 + 1j)

        if not (self.is_out_of_bounds(n)) or (memo and (n in self.visited)):
            return []

        if memo:
            self.visited.add(n)

        if n in self.splitters:
            return [n + (-1 + 0j), n + (1 + 0j)]

        return [n]


@aoc_day(day=7, year=2025, part=1)
def part1(puzzle_in: str):
    m = Map(puzzle_in)

    queue = [m.cursor]
    s = 0

    while queue:
        beam = queue.pop()

        nodes = m.successors(beam, memo=True)
        if len(nodes) > 1:
            s += 1

        for node in nodes:
            queue.append(node)

    return s


@aoc_day(day=7, year=2025, part=2)
def part2(puzzle_in: str):
    m = Map(puzzle_in)

    memo = {}

    def count_timelines_from(pos: complex):
        if pos in memo:
            return memo[pos]

        nodes = m.successors(pos)

        if not nodes:
            memo[pos] = 1
            return 1

        total = 0
        for node in nodes:
            total += count_timelines_from(node)

        memo[pos] = total
        return total

    return count_timelines_from(m.cursor)


_ = part1(), part2()
