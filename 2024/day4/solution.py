word_puzzles: list[str] = []

with open("input.txt") as f:
    for line in f:
        word_puzzles.append(line.strip())


def look_around(
    row_id: int,
    col_id: int,
    row_step: int,
    col_step: int,
    *,
    word: str,
    idx: int = 0,
) -> bool:
    if idx == len(word):
        return True

    if not (0 <= row_id < len(word_puzzles) and 0 <= col_id < len(word_puzzles[0])):
        return False

    if word_puzzles[row_id][col_id] != word[idx]:
        return False

    return look_around(
        row_id + row_step,
        col_id + col_step,
        row_step,
        col_step,
        word=word,
        idx=idx + 1,
    )


def find_occurences(word: str):
    word_len = len(word)

    for row_id, row in enumerate(word_puzzles):
        for col_id, col in enumerate(row):
            if col != word[0]:
                continue

            # horizontal forward
            group = row[col_id : col_id + word_len]
            if word == group:
                yield (row_id, col_id, row_id, col_id + word_len - 1)

            # horizontal backward
            group = row[col_id - word_len + 1 : col_id + 1][::-1]
            if word == group:
                yield (row_id, col_id - word_len + 1, row_id, col_id)

            # vertical downward
            if look_around(row_id, col_id, 1, 0, word=word):
                yield (row_id, col_id, row_id + word_len - 1, col_id)

            # vertical upward
            if look_around(row_id, col_id, -1, 0, word=word):
                yield (row_id, col_id, row_id - word_len + 1, col_id)

            # diagnal top left
            if look_around(row_id, col_id, -1, -1, word=word):
                yield (row_id, col_id, row_id - word_len + 1, col_id - word_len + 1)

            # diagonal top right
            if look_around(row_id, col_id, -1, 1, word=word):
                yield (row_id, col_id, row_id - word_len + 1, col_id + word_len - 1)

            # diagonal down left
            if look_around(row_id, col_id, 1, -1, word=word):
                yield (row_id, col_id, row_id + word_len - 1, col_id - word_len + 1)

            # diagonal down right
            if look_around(row_id, col_id, 1, 1, word=word):
                yield (row_id, col_id, row_id + word_len - 1, col_id + word_len - 1)


def find_crosses(word: str):
    word_len = len(word)
    if word_len % 2 == 0:
        raise ValueError(
            f"{word!r} is an evenly length string, could not determine its center on which crosses form."
        )

    middle_idx = word_len // 2
    reversed_word = word[::-1]

    diagonal_combinations = [
        (word, word),
        (word, reversed_word),
        (reversed_word, word),
        (reversed_word, reversed_word),
    ]

    for row_idx, row in enumerate(word_puzzles):
        for col_idx, col in enumerate(row):
            if col != word[middle_idx]:
                continue

            for top_left_diag, top_right_diag in diagonal_combinations:
                if look_around(
                    row_idx - middle_idx,
                    col_idx - middle_idx,
                    1,
                    1,
                    word=top_left_diag,
                ) and look_around(
                    row_idx - middle_idx,
                    col_idx + middle_idx,
                    1,
                    -1,
                    word=top_right_diag,
                ):
                    yield (row_idx, col_idx)


def part1() -> int:
    return len([occur for occur in find_occurences("XMAS")])


def part2() -> int:
    return len([cross for cross in find_crosses("MAS")])


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
