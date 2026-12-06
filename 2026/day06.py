from collections import defaultdict

from aoc import aoc_day

type Node = dict[int, list[int]]


def parse_nodes(instr_manual: str) -> Node:
    nodes = defaultdict(list)

    for instr in instr_manual.strip().split("\n"):
        lhs, rhs = instr.split("-")

        lhs_node = int(lhs)
        rights = [int(r) for r in rhs.split(",")]

        for right in rights:
            nodes[right].append(lhs_node)
            nodes[lhs_node].append(right)

    return nodes


def follow_nodes(nodes: Node):
    alive = set(nodes.keys())
    degrees = {node: len(neighbors) for node, neighbors in nodes.items()}

    while len(alive) > 1:
        boundary = []

        for node in alive:
            if degrees[node] <= 3:
                boundary.append(node)

        for node in boundary:
            alive.remove(node)

            for n in nodes[node]:
                if n in alive:
                    degrees[n] -= 1

    return alive.pop()


@aoc_day(day=6, year=2026, part=1)
def part1(puzzle_in: str):
    nodes = parse_nodes(puzzle_in)
    return follow_nodes(nodes)


@aoc_day(day=6, year=2026, part=2, sample=True)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
