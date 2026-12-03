import re

with open("input.txt") as f:
    corrupted_program = f.read()

VALID_PROGRAM = re.compile(r"(?:do(n\'t)?\(\)|mul\((\d+),(\d+)\))")


def part1() -> int:
    programs = VALID_PROGRAM.findall(corrupted_program)

    return sum(int(lhs) * int(rhs) for (*_, lhs, rhs) in programs if lhs and rhs)


def part2() -> int:
    enabled = True

    def parse_program(instruction: str, lhs: str, rhs: str):
        nonlocal enabled

        if instruction == "n't":  # don't
            enabled = False
            return 0
        elif not lhs and not rhs:  # do
            enabled = True
            return 0

        if enabled:
            return int(lhs) * int(rhs)

        return 0

    programs = VALID_PROGRAM.findall(corrupted_program)

    return sum(parse_program(instr, lhs, rhs) for (instr, lhs, rhs) in programs)


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
