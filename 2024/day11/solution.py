import math
from collections import Counter

with open("input.txt") as f:
    stones = list(map(int, f.read().strip().split(" ")))


def blink(
    initial: list[int],
    *,
    n: int,
) -> list[int]:
    def inner(stones: Counter, *, curr: int = 0):
        if curr == n:
            return stones

        new_ = Counter()

        for stone, count in stones.items():
            if stone == 0:
                new_[1] += count
                continue

            num_digits = math.floor(math.log10(stone)) + 1
            if num_digits % 2 == 0:
                half = 10 ** (num_digits // 2)
                lhs, rhs = divmod(stone, half)

                new_[lhs] += count
                new_[rhs] += count
                continue

            new_[stone * 2024] += count

        return inner(new_, curr=curr + 1)

    return inner(Counter(initial))


def part1() -> int:
    return sum(blink(stones, n=25).values())


def part2() -> int:
    return sum(blink(stones, n=75).values())


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
