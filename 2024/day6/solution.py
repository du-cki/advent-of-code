from enum import Enum

with open("input.txt") as file:
    board = file.read()


class Direction(Enum):
    North = (0, -1)
    East = (1, 0)
    West = (-1, 0)
    South = (0, 1)


def index_to_coordinates(board: str, index: int):
    if not len(board):
        return (0, 0)

    sp = board[: index + 1].splitlines(keepends=True)
    return len(sp[-1]) - 1, len(sp) - 1


def add_coordinates(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] + b[0], a[1] + b[1])


class Guard:
    def __init__(self, board: str):
        self.coords = index_to_coordinates(
            board,
            board.find("^"),
        )
        self.facing = Direction.North
        self.board = board.replace("^", ".").split("\n")

    def __repr__(self):
        return f"<Map coords={self.coords!r} facing={self.facing!r}>"

    def is_valid_tile(self, x: int, y: int) -> bool:
        return 0 <= y < len(self.board) and 0 <= x < len(self.board[y])

    def move_forward(self) -> bool:
        x, y = add_coordinates(self.coords, self.facing.value)

        if self.is_obfuscated():
            return False

        if self.is_valid_tile(x, y):
            self.coords = (x, y)
            return True

        return False

    def is_obfuscated(self) -> bool:
        x, y = add_coordinates(self.coords, self.facing.value)

        if not self.is_valid_tile(x, y):
            return True

        if self.board[y][x] == "#":
            return True

        return False

    def is_leaving_boundary(self) -> bool:
        x, y = add_coordinates(self.coords, self.facing.value)
        return not self.is_valid_tile(x, y)

    def turn_right(self):
        match self.facing:
            case Direction.North:
                self.facing = Direction.East
            case Direction.East:
                self.facing = Direction.South
            case Direction.South:
                self.facing = Direction.West
            case Direction.West:
                self.facing = Direction.North


def part1() -> int:
    guard = Guard(board)
    tiles = {
        guard.coords,
    }

    while not guard.is_leaving_boundary():
        if not guard.move_forward():  # can't move forward
            if guard.is_obfuscated():
                guard.turn_right()

        tiles.add(guard.coords)

    return len(tiles)


def part2() -> int:
    loop = 0

    for i, char in enumerate(board):
        if char != ".":
            continue

        new_board = board[:i] + "#" + board[i + 1 :]

        guard = Guard(new_board)
        tiles = {
            guard.coords: [guard.facing],
        }

        while not guard.is_leaving_boundary():
            if not guard.move_forward():
                if guard.is_obfuscated():
                    guard.turn_right()

            if guard.facing in tiles.get(guard.coords, []):
                loop += 1
                break

            tiles.setdefault(guard.coords, []).append(guard.facing)

    return loop


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
