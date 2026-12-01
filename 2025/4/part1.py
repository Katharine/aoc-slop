from aocd import get_data


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    accessible = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "@":
                continue
            neighbors = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "@":
                        neighbors += 1
            if neighbors < 4:
                accessible += 1
    return accessible


EXAMPLE = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 13, f"Expected 13, got {solve(EXAMPLE)}"
    print(solve(get_data(day=4, year=2025)))
