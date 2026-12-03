import re
from collections import deque

from aoc import aoc_day

TargetMask = int
ButtonMask = list[int]
A = list[int]


def parse_line(line: str, pattern: re.Pattern) -> tuple[TargetMask, ButtonMask, A]:
    m = pattern.fullmatch(line)
    groups = m.groups()

    target_str = groups[0]
    target_mask = 0
    for i, char in enumerate(target_str):
        if char == "#":
            target_mask |= 1 << i

    button_masks = []
    btns = groups[1]

    for btn in btns.split():
        b_mask = 0
        indices = [int(n) for n in btn[1:-1].split(",")]
        for idx in indices:
            b_mask |= 1 << idx

        button_masks.append(b_mask)

    a = []

    return (target_mask, button_masks, a)


def solve(target_mask: TargetMask, button_masks: ButtonMask):
    start_state = 0
    if start_state == target_mask:
        return 0

    q = deque([(start_state, 0)])
    visited = {start_state}

    while q:
        current_state, dist = q.popleft()

        for btn_mask in button_masks:
            new_state = current_state ^ btn_mask

            if new_state == target_mask:
                return dist + 1

            if new_state not in visited:
                visited.add(new_state)
                q.append((new_state, dist + 1))

    return 0


@aoc_day(day=10, year=2025, part=1)
def part1(puzzle_in: str):
    pattern = re.compile(r"\[([.#]+)\]((?: \([\d,]+\))+) {([\d,]+)}")

    total_presses = 0
    for line in puzzle_in.split("\n"):
        target_mask, button_mask, _ = parse_line(line, pattern)
        total_presses += solve(target_mask, button_mask)

    return total_presses


@aoc_day(day=10, year=2025, part=2, sample=True)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
