rules: list[tuple[int, int]] = []

with open("input.txt") as file:
    for line in file:
        if "|" in line:
            lhs, rhs = line.strip().split("|")
            rules.append((int(lhs), int(rhs)))
        else:
            pages = [
                [int(paper) for paper in page.split(",")]
                for page in file.read().strip().split("\n")
            ]


def validate_ruleset(
    page: list[int],
    lhs: int,
    rhs: int,
) -> bool:
    if not (lhs in page and rhs in page):
        return True

    lhs_page = page.index(lhs)
    rhs_page = page.index(rhs)

    if rhs_page > lhs_page:
        return True

    return False


def validate_page(page: list[int]) -> bool:
    return all(validate_ruleset(page, lhs, rhs) for (lhs, rhs) in rules)


def re_arrange_page(page: list[int]) -> list[int]:
    if validate_page(page):
        return page

    for lhs, rhs in rules:
        if validate_ruleset(page, lhs, rhs):
            continue

        if not (lhs in page and rhs in page):
            continue

        lhs_page = page.index(lhs)
        rhs_page = page.index(rhs)

        if lhs_page > rhs_page:
            b = page.pop(lhs_page)
            page.insert(rhs_page, b)

    return re_arrange_page(page)


def part1() -> int:
    return sum(page[len(page) // 2] for page in pages if validate_page(page))


def part2() -> int:
    incorr_pages = [page for page in pages if not validate_page(page)]

    return sum(re_arrange_page(page)[len(page) // 2] for page in incorr_pages)


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
