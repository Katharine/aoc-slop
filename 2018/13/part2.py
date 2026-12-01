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
    # [y, x, dx, dy, turn_state, alive]
    carts = []
    pos_to_cart = {}
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch in DIRS:
                dx, dy = DIRS[ch]
                cart = [y, x, dx, dy, 0, True]
                carts.append(cart)
                pos_to_cart[(y, x)] = cart
                row[x] = TRACK_UNDER[ch]

    while True:
        carts.sort(key=lambda c: (c[0], c[1]))
        for cart in carts:
            if not cart[5]:
                continue
            y, x, dx, dy, turn, _ = cart
            del pos_to_cart[(y, x)]
            nx, ny = x + dx, y + dy

            other = pos_to_cart.get((ny, nx))
            if other is not None:
                cart[5] = False
                other[5] = False
                del pos_to_cart[(ny, nx)]
                continue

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
            pos_to_cart[(ny, nx)] = cart

        carts = [c for c in carts if c[5]]
        if len(carts) == 1:
            last = carts[0]
            return f"{last[1]},{last[0]}"
        if len(carts) == 0:
            raise RuntimeError("No carts remaining")


EXAMPLE_PART2 = r"""/>-<\  
|   |  
| /<+-\
| | | v
\>+</ |
  |   ^
  \<->/"""


if __name__ == "__main__":
    assert solve(EXAMPLE_PART2) == "6,4", solve(EXAMPLE_PART2)
    data = get_data(day=13, year=2018)
    print(solve(data))
