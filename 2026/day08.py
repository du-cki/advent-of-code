from bisect import bisect_left

from aoc import aoc_day


def parse_inp(inp: str):
    return {p[0]: p[1] for pair in inp.split("\n") if (p := pair.split(": "))}


def char_at(pos: int, seed: str, lens: list[int]):
    while pos > len(seed):
        step = bisect_left(lens, pos)

        dest = range(lens[step - 1] + 1, lens[step] + 1)
        src = range(step, 2 * step)

        pos = src[::-1][dest.index(pos)]

    return seed[pos - 1]


def encode(seed, p_start, p_len) -> str:
    lens = [len(seed)]
    step = 1

    while lens[-1] < p_start + p_len + 1:
        lens.append(lens[-1] + step)
        step += 1

    return "".join(char_at(pos, seed, lens) for pos in range(p_start, p_start + p_len))


@aoc_day(day=8, year=2026, part=1)
def part1(puzzle_in: str):
    params = parse_inp(puzzle_in)

    seed = params["Seed"]
    p_start = int(params["Password start"])
    p_len = int(params["Password length"])

    return encode(seed, p_start, p_len)


@aoc_day(day=8, year=2026, part=2)
def part2(puzzle_in: str):
    params = parse_inp(puzzle_in)

    seed = params["Seed"]
    p_start = int(params["Password start"]) + 100_000_000_000_000
    p_len = int(params["Password length"])

    return encode(seed, p_start, p_len)


_ = part1(), part2()
