from aocd import get_data

EXAMPLE = r""".|...\....
|.-.\.....
.....|-...
........|.
..........
.........\
..../.\\..
.-.-/..|..
.|....-|.\
..//.|...."""


def count_energized(grid: list[str], start: tuple[int, int, int, int] = (0, 0, 0, 1)) -> int:
    rows = len(grid)
    cols = len(grid[0])
    seen: set[tuple[int, int, int, int]] = set()
    energized: set[tuple[int, int]] = set()
    stack = [start]

    while stack:
        state = stack.pop()
        if state in seen:
            continue
        r, c, dr, dc = state
        if not (0 <= r < rows and 0 <= c < cols):
            continue
        seen.add(state)
        energized.add((r, c))

        ch = grid[r][c]
        if ch == "." or (ch == "|" and dc == 0) or (ch == "-" and dr == 0):
            stack.append((r + dr, c + dc, dr, dc))
        elif ch == "/":
            ndr, ndc = -dc, -dr
            stack.append((r + ndr, c + ndc, ndr, ndc))
        elif ch == "\\":
            ndr, ndc = dc, dr
            stack.append((r + ndr, c + ndc, ndr, ndc))
        elif ch == "|":
            stack.append((r - 1, c, -1, 0))
            stack.append((r + 1, c, 1, 0))
        elif ch == "-":
            stack.append((r, c - 1, 0, -1))
            stack.append((r, c + 1, 0, 1))

    return len(energized)


def solve(data: str) -> int:
    grid = data.splitlines()
    return count_energized(grid)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 46, f"Expected 46, got {solve(EXAMPLE)}"
    data = get_data(day=16, year=2023)
    print(solve(data))
