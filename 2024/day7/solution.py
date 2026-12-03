from typing import Any

callibration_eqs: dict[int, list[int]] = {}

with open("input.txt") as f:
    for line in f:
        lhs, rhs = line.split(":")

        callibration_eqs[int(lhs)] = [int(r) for r in rhs.strip().split(" ")]


def evaluate_expressions(
    numbers: list[int],
    *,
    concat_op: bool = False,
) -> Any:
    total_terms = len(numbers)

    def helper(result: int, i: int) -> Any:
        if i == total_terms:
            yield result
            return

        yield from helper(result + numbers[i], i + 1)

        yield from helper(result * numbers[i], i + 1)

        if concat_op:
            yield from helper(int(f"{result}{numbers[i]}"), i + 1)

    yield from helper(numbers[0], 1)


def part1() -> int:
    return sum(
        next((result for result in evaluate_expressions(value) if result == key), 0)
        for (key, value) in callibration_eqs.items()
    )


def part2() -> int:
    return sum(
        next(
            (
                result
                for result in evaluate_expressions(value, concat_op=True)
                if result == key
            ),
            0,
        )
        for (key, value) in callibration_eqs.items()
    )


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
