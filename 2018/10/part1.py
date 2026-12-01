import re
from aocd import get_data

EXAMPLE = """position=< 9,  1> velocity=< 0,  2>
position=< 7,  0> velocity=<-1,  0>
position=< 3, -2> velocity=<-1,  1>
position=< 6, 10> velocity=<-2, -1>
position=< 2, -4> velocity=< 2,  2>
position=<-6, 10> velocity=< 2, -2>
position=< 1,  8> velocity=< 1, -1>
position=< 1,  7> velocity=< 1,  0>
position=<-3, 11> velocity=< 1, -2>
position=< 7,  6> velocity=<-1, -1>
position=<-2,  3> velocity=< 1,  0>
position=<-4,  3> velocity=< 2,  0>
position=<10, -3> velocity=<-1,  1>
position=< 5, 11> velocity=< 1, -2>
position=< 4,  7> velocity=< 0, -1>
position=< 8, -2> velocity=< 0,  1>
position=<15,  0> velocity=<-2,  0>
position=< 1,  6> velocity=< 1,  0>
position=< 8,  9> velocity=< 0, -1>
position=< 3,  3> velocity=<-1,  1>
position=< 0,  5> velocity=< 0, -1>
position=<-2,  2> velocity=< 2,  0>
position=< 5, -2> velocity=< 1,  2>
position=< 1,  4> velocity=< 2,  1>
position=<-2,  7> velocity=< 2, -2>
position=< 3,  6> velocity=<-1, -1>
position=< 5,  0> velocity=< 1,  0>
position=<-6,  0> velocity=< 2,  0>
position=< 5,  9> velocity=< 1, -2>
position=<14,  7> velocity=<-2,  0>
position=<-3,  6> velocity=< 2, -1>"""


def parse(data: str) -> list[tuple[int, int, int, int]]:
    return [tuple(map(int, re.findall(r"-?\d+", line))) for line in data.strip().splitlines()]


def bounds(points: list[tuple[int, int, int, int]], t: int) -> tuple[int, int, int, int]:
    xs = [x + vx * t for x, y, vx, vy in points]
    ys = [y + vy * t for x, y, vx, vy in points]
    return min(xs), max(xs), min(ys), max(ys)


def find_min_time(points: list[tuple[int, int, int, int]]) -> int:
    def metric(t: int) -> int:
        min_x, max_x, min_y, max_y = bounds(points, t)
        return (max_x - min_x) + (max_y - min_y)

    # Exponential search for upper bound where metric starts increasing
    lo, hi = 0, 1
    while metric(hi) < metric(hi + 1) or metric(hi) <= metric(lo):
        if metric(hi + 1) >= metric(hi):
            break
        lo = hi
        hi *= 2

    # Binary search on convex function metric(t)
    lo = 0
    while lo < hi:
        mid = (lo + hi) // 2
        if metric(mid) <= metric(mid + 1):
            hi = mid
        else:
            lo = mid + 1

    # Check small neighborhood by bounding box area to be 100% sure
    best_t = lo
    best_area = None
    for t in range(max(0, lo - 5), lo + 6):
        min_x, max_x, min_y, max_y = bounds(points, t)
        area = (max_x - min_x + 1) * (max_y - min_y + 1)
        if best_area is None or area < best_area:
            best_area = area
            best_t = t
    return best_t


def render(points: list[tuple[int, int, int, int]], t: int) -> str:
    min_x, max_x, min_y, max_y = bounds(points, t)
    coords = {(x + vx * t, y + vy * t) for x, y, vx, vy in points}
    rows = []
    for y in range(min_y, max_y + 1):
        rows.append("".join("#" if (x, y) in coords else "." for x in range(min_x, max_x + 1)))
    return "\n".join(rows)


def main() -> None:
    ex_points = parse(EXAMPLE)
    ex_t = find_min_time(ex_points)
    print(f"Example t={ex_t}:")
    print(render(ex_points, ex_t))
    assert ex_t == 3

    data = get_data(day=10, year=2018)
    points = parse(data)
    t = find_min_time(points)
    print(f"\nReal t={t}:")
    print(render(points, t))


if __name__ == "__main__":
    main()
