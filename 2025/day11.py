from aoc import aoc_day

Graph = dict[str, list[str]]


def parse(puzzle_in: str) -> Graph:
    return {
        cable: devices.split()
        for line in puzzle_in.split("\n")
        for cable, devices in [line.split(":")]
    }


def count_paths(
    current: str,
    exit_node: str,
    graph: Graph,
    cache: dict[str, int],
) -> int:
    if current == exit_node:
        return 1

    if current in cache:
        return cache[current]

    paths = 0
    neighbours = graph.get(current, [])

    for n in neighbours:
        paths_from_n = count_paths(n, exit_node, graph, cache)
        paths += paths_from_n

    cache[current] = paths
    return paths


@aoc_day(day=11, year=2025, part=1)
def part1(puzzle_in: str):
    graph = parse(puzzle_in)

    START = "you"
    END = "out"

    return count_paths(START, END, graph, {})


@aoc_day(day=11, year=2025, part=2)
def part2(puzzle_in: str):
    graph = parse(puzzle_in)

    START = "svr"
    END = "out"

    dac = "dac"
    fft = "fft"

    paths_a = 1
    paths_a *= count_paths(START, dac, graph, {})  # svr -> dac
    paths_a *= count_paths(dac, fft, graph, {})  # dac -> fft
    paths_a *= count_paths(fft, END, graph, {})  # fft -> out

    paths_b = 1
    paths_b *= count_paths(START, fft, graph, {})  # svr -> fft
    paths_b *= count_paths(fft, dac, graph, {})  # fft -> dac
    paths_b *= count_paths(dac, END, graph, {})  # dac -> out

    return paths_a + paths_b


_ = part1(), part2()
