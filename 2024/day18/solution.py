from collections import deque

with open("input.txt") as f:
    memory = [
        complex(int(xy[0]), int(xy[1].strip())) for line in f if (xy := line.split(","))
    ]


class Memory:
    def __init__(
        self,
        chunk: list[complex],
    ):
        self.chunk = chunk
        self.width = int(max(chunk, key=lambda xy: xy.real).real)
        self.height = int(max(chunk, key=lambda xy: xy.imag).imag)

        self.map = self.gen_map()

    def gen_map(self):
        grid = [["." for _ in range(self.width + 1)] for _ in range(self.height + 1)]

        for block in self.chunk:
            x, y = int(block.real), int(block.imag)
            grid[y][x] = "#"

        return grid

    def draw(self, movesets: set[complex]):
        map_ = self.gen_map()

        for move in movesets:
            x, y = int(move.real), int(move.imag)
            map_[y][x] = "O"

        print("\n".join(["".join(level) for level in map_]), end="\n\n")

    def traverse(self) -> set[complex]:
        directions = [-1j, 1j, -1, 1]
        start, end = 0j, complex(self.width, self.height)

        queue = deque([(start, [start])])
        visited = set()

        while queue:
            tile, path = queue.popleft()

            if tile == end:
                path.remove(0j)
                return path

            if tile in visited:
                continue

            visited.add(tile)

            for d in directions:
                new_tile = tile + d

                if not self.in_bounds(new_tile) or self._is(new_tile, item="#"):
                    continue

                queue.append((new_tile, path + [new_tile]))

        return []

    def in_bounds(self, tile: complex) -> bool:
        x, y = int(tile.real), int(tile.imag)

        return 0 <= x < self.width + 1 and 0 <= y < self.height + 1

    def _is(self, tile: complex, *, item: str) -> bool:
        x, y = int(tile.real), int(tile.imag)
        return self.map[y][x] == item


STARTING_CHUNK = 1024


def part1() -> int:
    chunk = memory[:STARTING_CHUNK]

    grid = Memory(chunk)
    path = grid.traverse()

    return len(path)


def part2() -> int:
    n = STARTING_CHUNK  # safe

    while n < len(memory):
        n += 1
        chunk = memory[:n]

        grid = Memory(chunk)
        path = grid.traverse()
        if not path:
            return memory[n - 1]

    return 0


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
