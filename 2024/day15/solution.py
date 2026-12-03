from copy import deepcopy
from enum import Enum

with open("smaller_input.txt") as f:
    raw_map, raw_moveset = f.read().split("\n\n")
    warehouse_map = [list(map_) for map_ in raw_map.split("\n")]

    moveset = raw_moveset.replace("\n", "")


class Direction(Enum):
    Up = complex(0, -1)
    Down = complex(0, 1)
    Left = complex(-1, 0)
    Right = complex(1, 0)


moveset_directions = {
    "^": Direction.Up,
    "v": Direction.Down,
    "<": Direction.Left,
    ">": Direction.Right,
}


class Warehouse:
    def __init__(self) -> None:
        self.warehouse = deepcopy(warehouse_map)
        self.pos = self.find_fish()
        self.START_POSITION = self.pos

        self.enlarged = False

    def get_all_boxes(self):
        for y, row in enumerate(self.warehouse):
            for x, col in enumerate(row):
                if col in ["O", "["]:
                    yield complex(x, y)

    def enlarge(self):
        if self.enlarged:
            raise ValueError("Warehouse already enlarged.")

        object_mapping = {
            "#": ["#", "#"],
            "O": ["[", "]"],
            ".": [".", "."],
            "@": ["@", "."],
        }

        new_warehouse: list[list[str]] = []
        for row in self.warehouse:
            new_row = []

            for col in row:
                obj = object_mapping[col]
                new_row.extend(obj)

            new_warehouse.append(new_row)

        self.warehouse = new_warehouse
        self.pos = self.find_fish()
        self.enlarged = True

    def visualize(self):
        sx, sy = int(self.START_POSITION.real), int(self.START_POSITION.imag)

        warehouse = deepcopy(self.warehouse)
        warehouse[sy][sx] = "."

        nx, ny = int(self.pos.real), int(self.pos.imag)
        warehouse[ny][nx] = "@"

        for row in warehouse:
            print("".join(row))

        warehouse[ny][nx] = "."

    def find_fish(self) -> complex:
        for y, row in enumerate(self.warehouse):
            for x, col in enumerate(row):
                if col == "@":
                    return complex(x, y)

        raise ValueError("Unreachable")

    def move_fish(self, direction: Direction) -> ...:
        tile_to_move = self.pos + direction.value

        if self.is_edge(tile_to_move):
            return  # we don't want the robot to move anywhere.

        if self.is_box(tile_to_move):
            moved = self.move_box(tile_to_move, direction)
            if not moved:
                return

        self.pos = tile_to_move

    def move_box(self, box: complex, direction: Direction) -> bool:
        x, y = int(box.real), int(box.imag)

        current_tile = box

        while not self.is_edge(current_tile):
            current_tile += direction.value

            if self.is_items(current_tile, items=["."]):
                dx, dy = int(current_tile.real), int(current_tile.imag)

                if self.enlarged:
                    return False
                else:
                    self.warehouse[dy][dx] = "O"
                    self.warehouse[y][x] = "."

                    return True  # moved

        return False  # not moved

    def is_items(self, tile: complex, *, items: list[str]) -> bool:
        x, y = int(tile.real), int(tile.imag)
        return self.warehouse[y][x] in items

    def is_box(self, tile: complex) -> bool:
        return self.is_items(tile, items=["O", "[", "]"])

    def is_edge(self, tile: complex) -> bool:
        return self.is_items(tile, items=["#"])


def part1() -> int:
    warehouse = Warehouse()

    for move in moveset:
        direction = moveset_directions[move]
        warehouse.move_fish(direction)

    return sum(100 * int(box.imag) + int(box.real) for box in warehouse.get_all_boxes())


def part2() -> int:
    warehouse = Warehouse()
    warehouse.enlarge()

    warehouse.visualize()

    for _ in range(2):
        print()
        warehouse.move_fish(Direction.Up)
        warehouse.visualize()

    return ...


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
