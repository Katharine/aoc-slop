from collections import Counter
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


def expand_3_steps(
    block3: tuple[str, ...],
    rules: dict[tuple[str, ...], tuple[str, ...]],
) -> list[tuple[str, ...]]:
    g = block3
    for _ in range(3):
        g = step(g, rules)
    # g is now 9x9; split into nine 3x3 blocks
    children: list[tuple[str, ...]] = []
    for br in range(3):
        for bc in range(3):
            sub = tuple(g[br * 3 + r][bc * 3 : (bc + 1) * 3] for r in range(3))
            children.append(sub)
    return children


def solve(data: str, iterations: int = 18) -> int:
    rules = parse_rules(data)
    counts: Counter[tuple[str, ...]] = Counter({INITIAL_GRID: 1})
    cache: dict[tuple[str, ...], list[tuple[str, ...]]] = {}

    cycles, rem = divmod(iterations, 3)
    for _ in range(cycles):
        next_counts: Counter[tuple[str, ...]] = Counter()
        for blk, cnt in counts.items():
            if blk not in cache:
                cache[blk] = expand_3_steps(blk, rules)
            for child in cache[blk]:
                next_counts[child] += cnt
        counts = next_counts

    total = 0
    for blk, cnt in counts.items():
        g = blk
        for _ in range(rem):
            g = step(g, rules)
        total += cnt * sum(row.count("#") for row in g)
    return total


if __name__ == "__main__":
    example = """../.# => ##./#../...
.#./..#/### => #..#/..../..../#..#"""
    assert solve(example, iterations=2) == 12

    data = get_data(day=21, year=2017)
    # Cross-check against direct simulation for small iteration counts
    rules = parse_rules(data)
    g = INITIAL_GRID
    for it in range(1, 10):
        g = step(g, rules)
        direct_count = sum(row.count("#") for row in g)
        fast_count = solve(data, iterations=it)
        assert direct_count == fast_count, f"Mismatch at iter {it}: {direct_count} != {fast_count}"
    assert solve(data, iterations=5) == 205

    print(solve(data, iterations=18))
