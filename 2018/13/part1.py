from aocd import get_data

DIRS = {
    "^": (0, -1),
    ">": (1, 0),
    "v": (0, 1),
    "<": (-1, 0),
}

TRACK_UNDER = {
    "^": "|",
    "v": "|",
    "<": "-",
    ">": "-",
}


def solve(data: str) -> str:
    grid = [list(line) for line in data.splitlines()]
    carts = []  # [y, x, dx, dy, turn_state]
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch in DIRS:
                dx, dy = DIRS[ch]
                carts.append([y, x, dx, dy, 0])
                row[x] = TRACK_UNDER[ch]

    positions = {(c[0], c[1]) for c in carts}

    while True:
        carts.sort(key=lambda c: (c[0], c[1]))
        for cart in carts:
            y, x, dx, dy, turn = cart
            positions.remove((y, x))
            nx, ny = x + dx, y + dy
            if (ny, nx) in positions:
                return f"{nx},{ny}"
            positions.add((ny, nx))

            cell = grid[ny][nx]
            if cell == "/":
                dx, dy = -dy, -dx
            elif cell == "\\":
                dx, dy = dy, dx
            elif cell == "+":
                if turn == 0:
                    dx, dy = dy, -dx  # left
                elif turn == 2:
                    dx, dy = -dy, dx  # right
                turn = (turn + 1) % 3
            elif cell not in ("|", "-"):
                raise ValueError(f"Cart derailed onto {cell!r} at ({nx}, {ny})")

            cart[0], cart[1], cart[2], cart[3], cart[4] = ny, nx, dx, dy, turn


EXAMPLE_1 = """|
v
|
|
|
^
|"""

EXAMPLE_2 = r"""/->-\        
|   |  /----\
| /-+--+-\  |
| | |  | v  |
\-+-/  \-+--/
  \------/   """


if __name__ == "__main__":
    assert solve(EXAMPLE_1) == "0,3", solve(EXAMPLE_1)
    assert solve(EXAMPLE_2) == "7,3", solve(EXAMPLE_2)
    data = get_data(day=13, year=2018)
    print(solve(data))
