from aoc import aoc_day


def shorest_length(barcode: str) -> int:
    n = len(barcode)

    for k in range(1, n + 1):
        for i in range(k):
            slot_chars = barcode[i::k]

            known = set(slot_chars) - {"?"}
            if len(known) > 1:
                break
        else:
            return k

    return n


@aoc_day(day=4, year=2026, part=1)
def part1(puzzle_in: str):
    total_instr = 0
    for barcode in puzzle_in.split("\n"):
        total_instr += shorest_length(barcode)

    return total_instr


@aoc_day(day=4, year=2026, part=2)
def part2(puzzle_in: str):
    barcode = "".join(puzzle_in.split("\n"))
    return shorest_length(barcode)


_ = part1(), part2()
