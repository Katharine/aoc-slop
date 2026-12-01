from aocd import get_data


def parse(data: str) -> list[tuple[int, int, int, int, int, int]]:
    stones = []
    for line in data.strip().splitlines():
        pos, vel = line.split("@")
        px, py, pz = (int(v.strip()) for v in pos.split(","))
        vx, vy, vz = (int(v.strip()) for v in vel.split(","))
        stones.append((px, py, pz, vx, vy, vz))
    return stones


def solve(data: str, lo: int = 200000000000000, hi: int = 400000000000000) -> int:
    stones = parse(data)
    n = len(stones)
    count = 0
    for i in range(n):
        x1, y1, _, vx1, vy1, _ = stones[i]
        for j in range(i + 1, n):
            x2, y2, _, vx2, vy2, _ = stones[j]
            det = vx2 * vy1 - vx1 * vy2
            if det == 0:
                continue
            dx = x2 - x1
            dy = y2 - y1
            n1 = dy * vx2 - dx * vy2
            n2 = vx1 * dy - vy1 * dx
            if det < 0:
                det = -det
                n1 = -n1
                n2 = -n2
            if n1 < 0 or n2 < 0:
                continue
            ix = x1 * det + vx1 * n1
            iy = y1 * det + vy1 * n1
            lo_d = lo * det
            hi_d = hi * det
            if lo_d <= ix <= hi_d and lo_d <= iy <= hi_d:
                count += 1
    return count


EXAMPLE = """\
19, 13, 30 @ -2,  1, -2
18, 19, 22 @ -1, -1, -2
20, 25, 34 @ -2, -2, -4
12, 31, 28 @ -1, -2, -1
20, 19, 15 @  1, -5, -3
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, 7, 27) == 2
    data = get_data(day=24, year=2023)
    print(solve(data))
