from aocd import get_data


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])
    h = rows - 2
    w = cols - 2

    start = (0, grid[0].index("."))
    goal = (rows - 1, grid[rows - 1].index("."))

    def has_blizzard(r: int, c: int, t: int) -> bool:
        ir = r - 1
        ic = c - 1
        return (
            grid[1 + (ir - t) % h][c] == "v"
            or grid[1 + (ir + t) % h][c] == "^"
            or grid[r][1 + (ic - t) % w] == ">"
            or grid[r][1 + (ic + t) % w] == "<"
        )

    def bfs(src: tuple[int, int], dst: tuple[int, int], start_t: int) -> int:
        positions = {src}
        t = start_t
        while positions:
            t += 1
            next_positions = set()
            for r, c in positions:
                for nr, nc in ((r, c), (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if (nr, nc) == dst:
                        return t
                    if (nr, nc) == src:
                        next_positions.add((nr, nc))
                    elif 1 <= nr <= h and 1 <= nc <= w and not has_blizzard(nr, nc, t):
                        next_positions.add((nr, nc))
            positions = next_positions
        raise RuntimeError(f"No path found from {src} to {dst} starting at {start_t}")

    t1 = bfs(start, goal, 0)
    t2 = bfs(goal, start, t1)
    t3 = bfs(start, goal, t2)
    return t3


if __name__ == "__main__":
    example = """#.######
#>>.<^<#
#.<..<<#
#>v.><>#
#<^v^^>#
######.#"""
    ex_ans = solve(example)
    assert ex_ans == 54, f"Expected 54, got {ex_ans}"
    print(f"Example: {ex_ans}")

    data = get_data(day=24, year=2022)
    ans = solve(data)
    print(f"Part 2: {ans}")
