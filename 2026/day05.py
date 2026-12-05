from collections.abc import Iterable
from enum import Enum
from itertools import product

from aoc import aoc_day


class Op(Enum):
    Append = 1
    Multiply = 2
    Divide = 3
    Replace = 4
    Octal = 5
    Backspace = 6


type Instruction = tuple[Op, int | tuple[str, str] | None]


def parse_btn(btn: str) -> Instruction:
    btn = btn.strip("[]")

    if btn.isdigit():
        return (Op.Append, int(btn))

    if btn.startswith("/"):
        return (Op.Divide, int(btn[1:]))

    if btn.startswith("*"):
        return (Op.Multiply, int(btn[1:]))

    if "->" in btn:
        lhs, rhs = btn.split("->")
        return (Op.Replace, (lhs, rhs))

    if btn == "oct":
        return (Op.Octal, None)

    if btn == "bksp":
        return (Op.Backspace, None)

    raise NotImplementedError


def compute(instrs: Iterable[Instruction], *, d: int | None = None) -> int:
    display: int = d or 0

    for instr in instrs:
        match instr:
            case (Op.Append, int(val)):
                if display == 0:
                    display = val
                else:
                    display = int(f"{display}{val}")
            case (Op.Multiply, int(val)):
                display *= val

            case (Op.Divide, int(val)):
                display //= val

            case (Op.Replace, (lhs, rhs)):
                display = int(str(display).replace(lhs, rhs))

            case (Op.Octal, _):
                display = int(f"{display:o}")

            case (Op.Backspace, _):
                display = int(str(display)[:-1] or "0")

    return display


@aoc_day(day=5, year=2026, part=1)
def part1(puzzle_in: str):
    btns = [parse_btn(btn) for btn in puzzle_in.split()]
    reachable = {0}

    for length in range(1, 4):
        for instrs in product(btns, repeat=length):
            reachable.add(compute(instrs))

    return sum(reachable)


@aoc_day(day=5, year=2026, part=2)
def part2(puzzle_in: str):
    btns = [parse_btn(btn) for btn in puzzle_in.split()]

    visited = {0}
    queue = [0]

    while queue:
        current = queue.pop()

        for btn in btns:
            n = compute([btn], d=current)

            if n > 9999:
                continue

            if n not in visited:
                visited.add(n)
                queue.append(n)

    return sum(visited)


_ = part1(), part2()
