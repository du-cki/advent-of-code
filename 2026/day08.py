from aoc import aoc_day


def parse_inp(inp: str):
    return {p[0]: p[1] for pair in inp.split("\n") if (p := pair.split(": "))}


@aoc_day(day=8, year=2026, part=1)
def part1(puzzle_in: str):
    params = parse_inp(puzzle_in)

    seed = params["Seed"]
    p_start = int(params["Password start"])
    p_len = int(params["Password length"])

    passwd = seed
    N = 1

    while len(passwd) < p_start + p_len - 1:
        seq = passwd[N - 1 : 2 * N - 1]
        passwd += seq[::-1]
        N += 1

    return passwd[p_start - 1 : p_start - 1 + p_len]


@aoc_day(day=8, year=2026, part=2)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
