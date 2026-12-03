import itertools

with open("input.txt") as f:
    disk_map = list(f.read().strip())


def as_chunks(n: int, iterable: list[str]):
    for i in range(0, len(iterable), n):
        yield iterable[i : i + n]


def re_arrange_blocks(
    blocks: list[str | int],
    *,
    move_whole_blocks: bool = False,
) -> list[str | int]:
    if move_whole_blocks:
        grouped = ["".join(map(str, group)) for _, group in itertools.groupby(blocks)]

        flat_blocks = "".join(str(x) for x in blocks)
        for group in grouped[::-1]:
            if "." in group:
                continue

            n_dots = len(group) * "."
            cutoff = flat_blocks.index(group[0])

            if n_dots in flat_blocks[:cutoff]:
                flat_blocks = flat_blocks.replace(group, n_dots).replace(
                    n_dots, group, 1
                )

        return [int(block) if block.isdigit() else block for block in flat_blocks]

    while "." in blocks:
        last_block = blocks.pop()
        if last_block != ".":
            nearest_free_space = blocks.index(".")
            blocks[nearest_free_space] = last_block

    return blocks


def blocks_checksum(blocks: list[int | str]):
    final = 0
    for i, block in enumerate(blocks):
        if isinstance(block, str) and not block.isdigit():
            continue

        final += i * int(block)

    return final


def compress_disk(disk: list[str], *, whole_blocks: bool = False) -> str:
    after: list[str | int] = []

    for id, (block, *free_space) in enumerate(as_chunks(2, disk)):
        after.extend([id] * int(block))
        after.extend(["."] * int((free_space and free_space[0]) or 0))

    return blocks_checksum(re_arrange_blocks(after, move_whole_blocks=whole_blocks))


def part1() -> int:
    return compress_disk(disk_map)


def part2() -> int:
    return compress_disk(disk_map, whole_blocks=True)


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
