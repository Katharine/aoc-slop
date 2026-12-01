from aocd import get_data


def solve(data: str) -> int:
    grid = data.splitlines()
    h = len(grid)
    w = max(len(row) for row in grid)
    grid = [row.ljust(w) for row in grid]

    r = 0
    c = grid[0].index("|")
    dr, dc = 1, 0
    steps = 0

    while 0 <= r < h and 0 <= c < w and grid[r][c] != " ":
        steps += 1
        if grid[r][c] == "+":
            candidates = []
            for ndr, ndc in ((-dc, dr), (dc, -dr)):
                nr, nc = r + ndr, c + ndc
                if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != " ":
                    candidates.append((ndr, ndc))
            assert len(candidates) == 1, f"Ambiguous turn at {(r, c)}: {candidates}"
            dr, dc = candidates[0]
        r += dr
        c += dc

    return steps


EXAMPLE = """\
     |          
     |  +--+    
     A  |  C    
 F---|--|-E---+ 
     |  |  |  D 
     +B-+  +--+ 
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 38, solve(EXAMPLE)
    data = get_data(day=19, year=2017)
    print(solve(data))
