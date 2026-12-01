from aocd import get_data

INITIAL_GRID = (
    ".#.",
    "..#",
    "###",
)


def parse_pattern(s: str) -> tuple[str, ...]:
    return tuple(s.split("/"))


def rotate(grid: tuple[str, ...]) -> tuple[str, ...]:
    n = len(grid)
    return tuple("".join(grid[n - 1 - c][r] for c in range(n)) for r in range(n))


def flip(grid: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(row[::-1] for row in grid)


def symmetries(grid: tuple[str, ...]) -> set[tuple[str, ...]]:
    res = set()
    cur = grid
    for _ in range(4):
        res.add(cur)
        res.add(flip(cur))
        cur = rotate(cur)
    return res


def parse_rules(data: str) -> dict[tuple[str, ...], tuple[str, ...]]:
    rules: dict[tuple[str, ...], tuple[str, ...]] = {}
    for line in data.strip().splitlines():
        lhs, rhs = line.split(" => ")
        in_pat = parse_pattern(lhs)
        out_pat = parse_pattern(rhs)
        for sym in symmetries(in_pat):
            rules[sym] = out_pat
    return rules


def step(grid: tuple[str, ...], rules: dict[tuple[str, ...], tuple[str, ...]]) -> tuple[str, ...]:
    size = len(grid)
    block = 2 if size % 2 == 0 else 3
    out_block = block + 1
    num_blocks = size // block
    new_rows: list[str] = []
    for br in range(num_blocks):
        row_chunks = [""] * out_block
        for bc in range(num_blocks):
            sub = tuple(
                grid[br * block + r][bc * block : (bc + 1) * block]
                for r in range(block)
            )
            enhanced = rules[sub]
            for r in range(out_block):
                row_chunks[r] += enhanced[r]
        new_rows.extend(row_chunks)
    return tuple(new_rows)


def solve(data: str, iterations: int = 5) -> int:
    rules = parse_rules(data)
    grid = INITIAL_GRID
    for _ in range(iterations):
        grid = step(grid, rules)
    return sum(row.count("#") for row in grid)


if __name__ == "__main__":
    example = """../.# => ##./#../...
.#./..#/### => #..#/..../..../#..#"""
    assert solve(example, iterations=2) == 12, f"Example failed: {solve(example, 2)}"

    data = get_data(day=21, year=2017)
    print(solve(data, iterations=5))
