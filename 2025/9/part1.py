from aocd import get_data


def solve(data: str) -> int:
    points = [tuple(map(int, line.split(","))) for line in data.strip().splitlines()]
    max_area = 0
    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i + 1 :]:
            area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
            if area > max_area:
                max_area = area
    return max_area


EXAMPLE = """\
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 50, solve(EXAMPLE)
    data = get_data(day=9, year=2025)
    print(solve(data))
