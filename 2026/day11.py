import re

from aoc import aoc_day

PATTERN = re.compile(
    r"(?P<LHS>[-\w\d]+) (?P<Op>[+-]) (?P<RHS>[-\w\d]+)"
    r"(?: if acc (?P<PredOp>[><]) (?P<PredNum>[-\w\d]+))?"
)


@aoc_day(day=11, year=2026, part=1)
def part1(puzzle_in: str):
    acc = 2026

    for line in puzzle_in.split("\n"):
        instr = line[6:]
        m = PATTERN.match(instr)
        if not m:
            continue

        gd = m.groupdict()

        if op := gd.get("PredOp"):
            n = int(gd["PredNum"])
            if op == "<" and acc >= n:
                continue

            if op == ">" and acc <= n:
                continue

        lhs = acc if gd.get("LHS") == "acc" else int(gd["LHS"])
        rhs = acc if gd.get("RHS") == "acc" else int(gd["RHS"])

        if gd.get("Op") == "-":
            acc = lhs - rhs
        elif gd.get("Op") == "+":
            acc = lhs + rhs

    return acc


@aoc_day(day=11, year=2026, part=2, sample=True)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
