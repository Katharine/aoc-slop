from aocd import get_data


def solve(data: str) -> str:
    grid = data.splitlines()
    h = len(grid)
    w = max(len(row) for row in grid)
    grid = [row.ljust(w) for row in grid]

    r = 0
    c = grid[0].index("|")
    dr, dc = 1, 0
    letters = []

    while 0 <= r < h and 0 <= c < w and grid[r][c] != " ":
        ch = grid[r][c]
        if ch.isalpha():
            letters.append(ch)
        elif ch == "+":
            candidates = []
            for ndr, ndc in ((-dc, dr), (dc, -dr)):
                nr, nc = r + ndr, c + ndc
                if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != " ":
                    candidates.append((ndr, ndc))
            assert len(candidates) == 1, f"Ambiguous turn at {(r, c)}: {candidates}"
            dr, dc = candidates[0]
        r += dr
        c += dc

    return "".join(letters)


EXAMPLE = """\
     |          
     |  +--+    
     A  |  C    
 F---|----E|--+ 
     |  |  |  D 
     +B-+  +--+ 
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == "ABCDEF", solve(EXAMPLE)
    data = get_data(day=19, year=2017)
    print(solve(data))
