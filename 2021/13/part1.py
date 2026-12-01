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


def solve(data: str) -> int:
    dots, folds = parse(data)
    axis, val = folds[0]
    return len(fold_once(dots, axis, val))


if __name__ == "__main__":
    assert solve(EXAMPLE) == 17
    data = get_data(day=13, year=2021)
    print(solve(data))
