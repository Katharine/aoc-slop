import re
from collections import deque
from aocd import get_data

EXAMPLE = """x=495, y=2..7
y=7, x=495..501
x=501, y=3..7
x=498, y=2..4
x=506, y=1..2
x=498, y=10..13
x=504, y=10..13
y=13, x=498..504"""


def simulate(data: str) -> tuple[int, int]:
    clay = set()
    line_re = re.compile(r"([xy])=(\d+), ([xy])=(\d+)\.\.(\d+)")
    for line in data.strip().splitlines():
        m = line_re.fullmatch(line.strip())
        if not m:
            raise ValueError(f"Unrecognized line: {line}")
        a1, v1, a2, v2, v3 = m.group(1), int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))
        if a1 == "x":
            for y in range(v2, v3 + 1):
                clay.add((v1, y))
        else:
            for x in range(v2, v3 + 1):
                clay.add((x, v1))

    min_y = min(y for _, y in clay)
    max_y = max(y for _, y in clay)
    min_x = min(min(x for x, _ in clay), 500) - 2
    max_x = max(max(x for x, _ in clay), 500) + 2
    width = max_x - min_x + 1

    # 0 = '.', 1 = '#', 2 = '|', 3 = '~'
    grid = [bytearray(width) for _ in range(max_y + 1)]
    for x, y in clay:
        grid[y][x - min_x] = 1

    sx = 500 - min_x
    grid[0][sx] = 2
    q = deque([(sx, 0)])

    while q:
        x, y = q.popleft()
        if grid[y][x] != 2 or y >= max_y:
            continue

        below = grid[y + 1][x]
        if below == 0:
            grid[y + 1][x] = 2
            q.append((x, y + 1))
            continue
        if below == 2:
            continue

        # below is solid (1 or 3): spread horizontally
        row = grid[y]
        below_row = grid[y + 1]

        lx = x
        while row[lx] != 1 and (below_row[lx] == 1 or below_row[lx] == 3):
            if row[lx] == 0:
                row[lx] = 2
            lx -= 1
        if row[lx] == 1:
            left_wall = True
        else:
            left_wall = False
            if row[lx] == 0:
                row[lx] = 2
                q.append((lx, y))
            elif below_row[lx] == 0:
                below_row[lx] = 2
                q.append((lx, y + 1))

        rx = x
        while row[rx] != 1 and (below_row[rx] == 1 or below_row[rx] == 3):
            if row[rx] == 0:
                row[rx] = 2
            rx += 1
        if row[rx] == 1:
            right_wall = True
        else:
            right_wall = False
            if row[rx] == 0:
                row[rx] = 2
                q.append((rx, y))
            elif below_row[rx] == 0:
                below_row[rx] = 2
                q.append((rx, y + 1))

        if left_wall and right_wall:
            for cx in range(lx + 1, rx):
                row[cx] = 3
            if y > 0:
                above_row = grid[y - 1]
                for cx in range(lx + 1, rx):
                    if above_row[cx] == 2:
                        q.append((cx, y - 1))

    flowing = 0
    settled = 0
    for y in range(min_y, max_y + 1):
        row = grid[y]
        flowing += row.count(2)
        settled += row.count(3)
    return flowing + settled, settled


def solve(data: str) -> int:
    total, _ = simulate(data)
    return total


if __name__ == "__main__":
    ex_total, ex_settled = simulate(EXAMPLE)
    assert ex_total == 57, f"Expected 57, got {ex_total}"
    assert ex_settled == 29, f"Expected 29 settled, got {ex_settled}"
    data = get_data(day=17, year=2018)
    print(solve(data))
