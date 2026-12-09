from aocd import get_data

DIRS = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}
OPP = {"N": "S", "S": "N", "W": "E", "E": "W"}
SHAPES = {
    "|": frozenset(["N", "S"]),
    "-": frozenset(["W", "E"]),
    "F": frozenset(["S", "E"]),
    "7": frozenset(["S", "W"]),
    "L": frozenset(["N", "E"]),
    "J": frozenset(["N", "W"]),
}
COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def solve(data: str) -> int:
    grid = [list(line) for line in data.splitlines()]
    rows, cols = len(grid), len(grid[0])

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue
                must = set()
                cannot = set()
                for d, (dr, dc) in DIRS.items():
                    nr, nc = r + dr, c + dc
                    if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == "#":
                        cannot.add(d)
                    elif grid[nr][nc] in SHAPES:
                        if OPP[d] in SHAPES[grid[nr][nc]]:
                            must.add(d)
                        else:
                            cannot.add(d)
                candidates = [
                    shape
                    for shape, dirs in SHAPES.items()
                    if must <= dirs and not (cannot & dirs)
                ]
                assert candidates, f"No valid shape at ({r}, {c})"
                if len(candidates) == 1:
                    grid[r][c] = candidates[0]
                    changed = True

    total = 0
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch in COSTS:
                total += COSTS[ch] * (1 + r + 1000 * c)
    return total


if __name__ == "__main__":
    print(solve(get_data(day=9, year=2026)))
