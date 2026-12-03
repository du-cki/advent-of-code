def min_max(a: int, b: int) -> int:
    if a > b:
        return a - b

    return b - a


def insert_sorted(target: list[int], num: int):
    for idx, val in enumerate(target):
        if num < val:
            target.insert(idx, num)

            return target

    target.append(num)
    return target


left_loc_id: list[int] = []
right_loc_id: list[int] = []

with open("input.txt") as f:
    for line in f:
        left, right = line.split()

        insert_sorted(left_loc_id, int(left))
        insert_sorted(right_loc_id, int(right))


def part1() -> int:
    return sum(min_max(lhs, rhs) for (lhs, rhs) in zip(left_loc_id, right_loc_id))


def part2() -> int:
    return sum(lhs * count for lhs in left_loc_id if (count := right_loc_id.count(lhs)))


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
