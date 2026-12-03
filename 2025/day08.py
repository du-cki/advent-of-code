import math

from aoc import aoc_day

Coords = tuple[int, int, int]


class UnionFind:
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
        self.size = [1 for _ in range(n)]

    def find(self, x: int):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        rootA = self.find(a)
        rootB = self.find(b)

        if rootA == rootB:
            return False

        if self.size[rootA] < self.size[rootB]:
            rootA, rootB = rootB, rootA

        self.parent[rootB] = rootA
        self.size[rootA] += self.size[rootB]

        return True


def euclidean_distance(p1: Coords, p2: Coords) -> float:
    x1, y1, z1 = p1
    x2, y2, z2 = p2

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def collect_coords(puzzle_in: str):
    return [tuple(map(int, line.split(","))) for line in puzzle_in.split("\n")]


def solve(puzzle_in: str, single_circuit: bool = False, K: int = 1000):
    coords = collect_coords(puzzle_in)

    n = len(coords)
    uf = UnionFind(n)

    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            d = euclidean_distance(coords[i], coords[j])
            pairs.append((d, i, j))

    pairs.sort(key=lambda p: p[0])

    connections_made = 0
    components = n

    for dist, i, j in pairs:
        if not single_circuit and connections_made >= K:
            break

        same = uf.find(i) == uf.find(j)

        if not same:
            uf.union(i, j)
            components -= 1

            if single_circuit and components == 1:
                # Part 2 logic ends here
                return coords[i][0] * coords[j][0]

        connections_made += 1

    component_size = {}
    for i in range(n):
        root = uf.find(i)
        component_size[root] = component_size.get(root, 0) + 1

    sizes = sorted(component_size.values(), reverse=True)

    return sizes[0] * sizes[1] * sizes[2]


@aoc_day(day=8, year=2025, part=1)
def part1(puzzle_in: str):
    return solve(puzzle_in, K=1000)


@aoc_day(day=8, year=2025, part=2)
def part2(puzzle_in: str):
    return solve(puzzle_in, single_circuit=True, K=1000)


_ = part1(), part2()
