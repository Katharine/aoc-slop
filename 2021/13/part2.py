from aocd import get_data

EXAMPLE = """6,10
0,14
9,10
0,3
10,4
4,11
6,0
6,12
4,1
0,13
10,12
3,4
3,0
8,4
1,10
2,14
8,10
9,0

fold along y=7
fold along x=5"""

EXAMPLE_EXPECTED = """#####
#...#
#...#
#...#
#####"""


def parse(data: str) -> tuple[set[tuple[int, int]], list[tuple[str, int]]]:
    dots_sec, folds_sec = data.strip().split("\n\n")
    dots: set[tuple[int, int]] = set()
    for line in dots_sec.splitlines():
        x, y = map(int, line.split(","))
        dots.add((x, y))
    folds: list[tuple[str, int]] = []
    for line in folds_sec.splitlines():
        inst = line.removeprefix("fold along ")
        axis, val = inst.split("=")
        folds.append((axis, int(val)))
    return dots, folds


def fold_once(dots: set[tuple[int, int]], axis: str, val: int) -> set[tuple[int, int]]:
    out: set[tuple[int, int]] = set()
    for x, y in dots:
        if axis == "x":
            assert x != val
            nx = 2 * val - x if x > val else x
            out.add((nx, y))
        else:
            assert y != val
            ny = 2 * val - y if y > val else y
            out.add((x, ny))
    return out


def render(dots: set[tuple[int, int]]) -> str:
    min_x = min(x for x, _ in dots)
    max_x = max(x for x, _ in dots)
    min_y = min(y for _, y in dots)
    max_y = max(y for _, y in dots)
    return "\n".join(
        "".join("#" if (x, y) in dots else "." for x in range(min_x, max_x + 1))
        for y in range(min_y, max_y + 1)
    )


def solve(data: str) -> str:
    dots, folds = parse(data)
    for axis, val in folds:
        dots = fold_once(dots, axis, val)
    return render(dots)


if __name__ == "__main__":
    assert solve(EXAMPLE) == EXAMPLE_EXPECTED
    data = get_data(day=13, year=2021)
    print(solve(data))
