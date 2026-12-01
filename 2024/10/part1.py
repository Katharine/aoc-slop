from collections import deque
from aocd import get_data


def solve(data: str) -> int:
    grid = [line.strip() for line in data.strip().splitlines() if line.strip()]
    rows = len(grid)
    cols = len(grid[0])

    total = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "0":
                continue
            q = deque([(r, c, 0)])
            visited = {(r, c)}
            nines = set()
            while q:
                cr, cc, h = q.popleft()
                if h == 9:
                    nines.add((cr, cc))
                    continue
                nh = h + 1
                nh_ch = str(nh)
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                        if grid[nr][nc] == nh_ch:
                            visited.add((nr, nc))
                            q.append((nr, nc, nh))
            total += len(nines)
    return total


if __name__ == "__main__":
    ex1 = """0123
1234
8765
9876"""
    assert solve(ex1) == 1

    ex2 = """...0...
...1...
...2...
6543456
7.....7
8.....8
9.....9"""
    assert solve(ex2) == 2

    ex3 = """..90..9
...1.98
...2..7
6543456
765.987
876....
987...."""
    assert solve(ex3) == 4

    ex4 = """10..9..
2...8..
3...7..
4567654
...8..3
...9..2
.....01"""
    assert solve(ex4) == 3

    ex5 = """89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732"""
    assert solve(ex5) == 36

    data = get_data(day=10, year=2024)
    print(solve(data))
