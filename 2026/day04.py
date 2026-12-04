from aoc import aoc_day


def shorest_length(barcode: str) -> int:
    n = len(barcode)

    for k in range(1, n):
        is_valid = True

        slots: list[None | str] = [None] * k
        for i, curr in enumerate(barcode):
            if curr != "?":
                slot_index = i % k

                if slots[slot_index] is None:
                    slots[slot_index] = curr
                elif slots[slot_index] != curr:
                    is_valid = False
                    break

        if is_valid:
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
