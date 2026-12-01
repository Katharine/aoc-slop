from collections import deque
from aocd import get_data


def solve(data: str) -> int:
    grid = [line.strip() for line in data.strip().splitlines() if line.strip()]
    rows = len(grid)
    cols = len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    total_price = 0

    for r in range(rows):
        for c in range(cols):
            if visited[r][c]:
                continue
            plant = grid[r][c]
            queue = deque([(r, c)])
            visited[r][c] = True
            area = 0
            fences = set()

            while queue:
                cr, cc = queue.popleft()
                area += 1
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == plant:
                        if not visited[nr][nc]:
                            visited[nr][nc] = True
                            queue.append((nr, nc))
                    else:
                        fences.add((cr, cc, dr, dc))

            sides = 0
            for fr, fc, dr, dc in fences:
                if dr != 0:
                    # Horizontal fence segment (top or bottom edge); check left neighbor
                    if (fr, fc - 1, dr, dc) not in fences:
                        sides += 1
                else:
                    # Vertical fence segment (left or right edge); check top neighbor
                    if (fr - 1, fc, dr, dc) not in fences:
                        sides += 1

            total_price += area * sides

    return total_price


if __name__ == "__main__":
    ex1 = """
AAAA
BBCD
BBCC
EEEC
"""
    ex2 = """
OOOOO
OXOXO
OOOOO
OXOXO
OOOOO
"""
    ex3 = """
EEEEE
EXXXX
EEEEE
EXXXX
EEEEE
"""
    ex4 = """
AAAAAA
AAABBA
AAABBA
ABBAAA
ABBAAA
AAAAAA
"""
    ex5 = """
RRRRIICCFF
RRRRIICCCF
VVRRRCCFFF
VVRCCCJFFF
VVVVCJJCFE
VVIVCCJJEE
VVIIICJJEE
MIIIIIJJEE
MIIISIJEEE
MMMISSJEEE
"""
    assert solve(ex1) == 80
    assert solve(ex2) == 436
    assert solve(ex3) == 236
    assert solve(ex4) == 368
    assert solve(ex5) == 1206

    data = get_data(day=12, year=2024)
    print(solve(data))
