import numpy as np

instructions: list[dict[str, complex]] = []

with open("input.txt") as f:
    raw_instr = f.read()

for instr in raw_instr.split("\n\n"):
    final_instr: dict[str, complex] = {}

    for instruction in instr.split("\n"):
        if not instruction:
            continue

        *name, dx, dy = instruction.split()

        x, y = int(dx[2:-1]), int(dy[2:])

        # Button A: X+23, Y+68
        if name[0] == "Button":
            btn_name = name[1][:-1]

            final_instr[btn_name] = complex(x, y)

        # Prize: X+23, Y+68
        elif name[0] == "Prize:":
            final_instr["prize"] = complex(x, y)

    instructions.append(final_instr)


def linearly_solve(
    instr: dict[str, complex], *, offset: int = 0
) -> tuple[float, float]:
    a, b, prize = instr["A"], instr["B"], instr["prize"]

    x1, y1 = int(a.real), int(a.imag)
    x2, y2 = int(b.real), int(b.imag)

    px, py = int(prize.real) + offset, int(prize.imag) + offset

    A = np.array([[x1, x2], [y1, y2]])
    B = np.array([px, py])

    m, n = np.linalg.solve(A, B)

    return round(m, 4), round(n, 4)


def part1() -> int:
    a_cost, b_cost = 3, 1

    return sum(
        a_cost * int(m) + b_cost * int(n)
        for instr in instructions
        for m, n in [linearly_solve(instr)]
        if m.is_integer() and n.is_integer()
    )


def part2() -> int:
    a_cost, b_cost = 3, 1
    offset = 10000000000000

    return sum(
        a_cost * int(m) + b_cost * int(n)
        for instr in instructions
        for m, n in [linearly_solve(instr, offset=offset)]
        if m.is_integer() and n.is_integer()
    )


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
