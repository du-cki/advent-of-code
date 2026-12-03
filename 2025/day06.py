from aoc import aoc_day


def parse_table(lines: list[str]) -> list[list[str]]:
    max_len = len(lines[0])
    column_mask = [False] * max_len

    for line in lines:
        for i, char in enumerate(line):
            if not char.isspace():
                column_mask[i] = True

    boundaries = []
    in_column = False
    start_index = -1

    for i, is_data in enumerate(column_mask):
        if is_data and not in_column:
            start_index = i
            in_column = True
        elif not is_data and in_column:
            boundaries.append((start_index, i))
            in_column = False

    # for when there is padded space at the end of the line
    if in_column:
        boundaries.append((start_index, max_len))

    parsed_rows = []
    for line in lines:
        row = []
        for start, end in boundaries:
            column_value = line[start : min(end, len(line))]
            row.append(column_value)

        parsed_rows.append(row)

    return parsed_rows


@aoc_day(day=6, year=2025, part=1)
def part1(puzzle_in: str):
    s = puzzle_in.split("\n")

    cols = s[:-1]
    ops = s[-1].split()

    x = [0] * len(ops)

    for col in cols:
        for i, (row, op) in enumerate(zip(col.split(), ops)):
            if op == "*":
                x[i] = (x[i] or 1) * int(row)
            elif op == "+":
                x[i] = x[i] + int(row)

    return sum(x)


@aoc_day(day=6, year=2025, part=2)
def part2(puzzle_in: str):
    s = puzzle_in.split("\n")

    cols = s[:-1]
    ops = s[-1].split()

    table = parse_table(cols)
    x = 0

    for n in range(len(table[0])):
        t = [t[n] for t in table]
        op = ops[n]

        d = 0
        for n in zip(*t):
            num = int("".join(n))
            if op == "+":
                d += num
            else:
                d = (d or 1) * num

        x += d

    return x


_ = part1(), part2()
