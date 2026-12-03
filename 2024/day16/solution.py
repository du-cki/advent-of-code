from copy import deepcopy


with open("input.txt") as f:
    maze = [list(row) for row in f.read().split("\n")]


class Maze:
    def __init__(self) -> None:
        self.maze = deepcopy(maze)
        self.pos = self.find_reindeer()

    def visualize_path(self, movesets: list[complex]):
        maze = deepcopy(self.maze)

        for move in movesets:
            x, y = int(move.real), int(move.imag)
            maze[y][x] = "@"

        print("\n".join(["".join(row) for row in maze]), end="\n\n")

    def find_reindeer(self) -> complex:
        for y, row in enumerate(self.maze):
            for x, col in enumerate(row):
                if col == "S":
                    return complex(x, y)

        raise ValueError("Unreachable")

    def solve(self) -> list[tuple[list[complex], int]]:
        dd = [-1j, 1j, -1, 1]
        all_solutions = []

        def get_rotation_cost(current_dir: complex, new_dir: complex) -> int:
            return 0 if current_dir == new_dir else 1000

        stack = [(self.pos, -1, [self.pos], 0)]

        while stack:
            current_tile, current_dir, movesets, score = stack.pop()

            if self.is_item(current_tile, item="E"):
                print("Found solution", len(all_solutions), "Score:", score)
                all_solutions.append((movesets[:], score))
                continue

            for new_dir in dd:
                new_tile = current_tile + new_dir

                if new_tile in movesets or self.is_edge(new_tile):
                    continue

                rotation_cost = get_rotation_cost(current_dir, new_dir)

                stack.append(
                    (
                        new_tile,
                        new_dir,
                        movesets + [new_tile],
                        score + 1 + rotation_cost,
                    )
                )

        return all_solutions

    def is_item(self, tile: complex, *, item: str) -> bool:
        x, y = int(tile.real), int(tile.imag)
        return self.maze[y][x] == item

    def is_edge(self, tile: complex) -> bool:
        return self.is_item(tile, item="#")


def part1() -> int:
    maze = Maze()
    solutions = maze.solve()

    shortest, score = min(solutions, key=lambda s: s[1])

    # maze.visualize_path(shortest)
    print(len(solutions))

    return score


def part2() -> int:
    return 0


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
