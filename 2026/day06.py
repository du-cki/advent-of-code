import math
from collections import defaultdict, deque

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


def run_bfs(start: int, nodes: Node) -> dict[int, int]:
    dist = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for n in nodes[current]:
            if n not in dist:
                dist[n] = dist[current] + 1
                queue.append(n)

    return dist


def get_local_coordinates(nodes: Node) -> dict[int, complex]:
    N = math.isqrt(len(nodes))
    corners = [node for node, edges in nodes.items() if len(edges) == 2]

    d1 = run_bfs(corners[0], nodes)

    c2 = next(c for c in corners if d1[c] == N - 1)
    d2 = run_bfs(c2, nodes)

    return {
        node: complex(
            (d1[node] - d2[node] + N - 1) // 2,
            d1[node] - ((d1[node] - d2[node] + N - 1) // 2),
        )
        for node in nodes
    }


@aoc_day(day=6, year=2026, part=1)
def part1(puzzle_in: str):
    nodes = parse_nodes(puzzle_in)
    local = get_local_coordinates(nodes)

    N = math.isqrt(len(nodes))
    target = complex(N // 2, N // 2)

    for node, coord in local.items():
        if coord == target:
            return node

    return ...


@aoc_day(day=6, year=2026, part=2)
def part2(puzzle_in: str):
    nodes = parse_nodes(puzzle_in)

    local = get_local_coordinates(nodes)
    ref = {1: 47 + 30j, 2: 29 + 59j, 3: 56 + 35j}

    # fmt: off
    transforms = [
        lambda c: c,                  lambda c: c * 1j,
        lambda c: c * -1,             lambda c: c * -1j,
        lambda c: c.conjugate(),      lambda c: c.conjugate() * 1j,
        lambda c: c.conjugate() * -1, lambda c: c.conjugate() * -1j
    ]
    # fmt: on

    for _ in transforms:
        c1, c2, c3 = _(local[1]), _(local[2]), _(local[3])
        offset = ref[1] - c1

        if c2 + offset == ref[2] and c3 + offset == ref[3]:
            c2026 = _(local[2026]) + offset
            return f"{int(c2026.real)},{int(c2026.imag)}"

    return ...


_ = part1(), part2()
