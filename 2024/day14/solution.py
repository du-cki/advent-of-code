import pathlib
from PIL import Image

WIDTH, HEIGHT = 101, 103
robots: list[dict[str, complex]] = []

with open("input.txt") as f:
    for line in f:
        items = line.strip().split()

        pos: dict[str, complex] = {}

        for item in items:
            item_type = item[:1]
            x, y = item[2:].split(",")

            pos[item_type] = complex(int(x), int(y))

        robots.append(pos)


class Robot:
    def __init__(
        self,
        robot: dict[str, complex],
        *,
        width: int,
        height: int,
    ):
        self.pos = robot["p"]
        self.vel = robot["v"]

        self.width = width
        self.height = height

    def move(self):
        px, py = self.pos.real, self.pos.imag
        vx, vy = self.vel.real, self.vel.imag

        dx, dy = (
            (px + vx) % self.width,
            (py + vy) % self.height,
        )

        self.pos = complex(dx, dy)

    def move_steps(self, n: int):
        for _ in range(n):
            self.move()

    @property
    def quadrant(self) -> int:
        width = self.width // 2
        height = self.height // 2

        px, py = self.pos.real, self.pos.imag

        if width > px and height > py:
            quadrant = 1
        elif width < px and height > py:
            quadrant = 2
        elif width < px and height < py:
            quadrant = 3
        elif width > px and height < py:
            quadrant = 4
        else:
            quadrant = 0

        return quadrant


def part1() -> int:
    quadrants = {1: 0, 2: 0, 3: 0, 4: 0}

    for robot in robots:
        bot = Robot(robot, width=WIDTH, height=HEIGHT)
        bot.move_steps(100)

        if bot.quadrant > 0:
            quadrants[bot.quadrant] += 1

    return quadrants[1] * quadrants[2] * quadrants[3] * quadrants[4]


def part2() -> int:
    bots = [Robot(bot, width=WIDTH, height=HEIGHT) for bot in robots]

    for nth in range(WIDTH * HEIGHT):
        with Image.new(
            mode="RGB",
            size=(WIDTH, HEIGHT),
            color=0x000000,
        ) as img:
            for bot in bots:
                bot.move()
                x, y = int(bot.pos.real), int(bot.pos.imag)

                img.putpixel((x, y), (255, 255, 255))

            img.save(f"images/{nth + 1}.png", format="PNG")

    files = sorted(
        [file for file in pathlib.Path("./images").glob("*.png")],
        key=lambda f: f.stat().st_size,
    )

    return int(files[0].name[: -len(".png")])


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
