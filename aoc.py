import pathlib
import time
import urllib.request
from collections.abc import Callable
from datetime import datetime
from functools import wraps
from typing import TypeVar


def get_input_file(*, day: int, year: int, sample: bool):
    dir = pathlib.Path.cwd()
    if dir.name.isdigit():
        dir = dir.parent

    path = dir / ".aoc"
    path.mkdir(exist_ok=True, parents=True)

    path /= f"{year}.{day}" + (".sample" if sample else "") + ".txt"

    return path


def scaffold_template(*, day: int, year: int):
    template = f"""
from aoc import aoc_day


@aoc_day(day={day}, year={year}, part=1, sample=True)
def part1(puzzle_in: str):
    return ...


@aoc_day(day={day}, year={year}, part=2, sample=True)
def part2(puzzle_in: str):
    return ...


_ = part1(), part2()
""".strip()

    dir = pathlib.Path.cwd()
    if not dir.name.isdigit():
        dir /= str(year)

    dir.mkdir(exist_ok=True, parents=True)

    file = dir / f"day{day:02d}.py"
    if file.exists():
        raise Exception("→ A aoc_day file for this day already exists.")

    file.write_text(template)
    print("→ Created a new aoc_day file!")

    sample_input = input("→ Sample Input [optional]:\n")
    if not sample_input:
        return

    path = get_input_file(day=day, year=year, sample=True)

    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(sample_input.strip())


def get_session():
    dir = pathlib.Path.cwd()
    if dir.name.isdigit():
        dir = dir.parent

    with open(dir / ".session", "r") as fp:
        return fp.read().strip()


def input_for(*, day: int, year: int, sample: bool):
    now = datetime.now()

    day = day or now.day
    year = year or now.year

    path = get_input_file(day=day, year=year, sample=sample)
    if path.exists():
        return path.open().read()

    if sample:
        raise Exception(
            f"→ No sample input found, please create one yourself at {path}"
        )

    print(f"→ Fetching D{day}-Y{year} input...\n")

    cookies = {"session": get_session()}
    cookie = "; ".join(f"{k}={v}" for k, v in cookies.items())

    req = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={
            "Cookie": cookie,
            "User-Agent": "github.com/du-cki/advent-of-code",
        },
    )

    with urllib.request.urlopen(req) as resp:
        text = resp.read().decode("utf-8")

    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(text)

    return text


def humanize(seconds: float) -> str:
    if seconds < 1:
        ms = seconds * 1000
        return f"{int(ms)}ms" if ms.is_integer() else f"{ms:.3f}ms"

    minutes = int(seconds // 60)
    secs = seconds % 60

    if minutes > 0:
        return f"{minutes}m{int(secs)}s" if secs.is_integer() else f"{minutes}m{secs}s"

    return f"{int(seconds)}s" if seconds.is_integer() else f"{seconds:.3f}s"


R = TypeVar("R")


def aoc_day(day: int, year: int, *, part: int, sample: bool = False):
    def decorator(func: Callable[[str], R]) -> Callable[[], R]:
        @wraps(func)
        def wrapper():
            puzzle_in = input_for(year=year, day=day, sample=sample).strip()

            start = time.perf_counter()
            result = func(puzzle_in)

            print(
                f"→ Part {part}: {result} (took: {humanize(time.perf_counter() - start)})"
            )

            return result

        return wrapper

    return decorator


if __name__ == "__main__":
    import sys

    now = datetime.now()

    day = sys.argv[1] if len(sys.argv) == 2 else now.day
    year = now.year

    scaffold_template(day=int(day), year=year)
