from aocd import get_data


def parse_grid(text: str) -> int:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    mask = 0
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                mask |= 1 << (r * 5 + c)
    return mask


def step(mask: int) -> int:
    nxt = 0
    for r in range(5):
        for c in range(5):
            idx = r * 5 + c
            adj = 0
            if r > 0 and (mask & (1 << (idx - 5))):
                adj += 1
            if r < 4 and (mask & (1 << (idx + 5))):
                adj += 1
            if c > 0 and (mask & (1 << (idx - 1))):
                adj += 1
            if c < 4 and (mask & (1 << (idx + 1))):
                adj += 1
            has_bug = bool(mask & (1 << idx))
            if (has_bug and adj == 1) or (not has_bug and adj in (1, 2)):
                nxt |= 1 << idx
    return nxt


def solve(text: str) -> int:
    state = parse_grid(text)
    seen = {state}
    while True:
        state = step(state)
        if state in seen:
            return state
        seen.add(state)


if __name__ == "__main__":
    example = """\
....#
#..#.
#..##
..#..
#....
"""
    ex_steps = [
        """\
#..#.
####.
###.#
##.##
.##..
""",
        """\
#####
....#
....#
...#.
#.###
""",
        """\
#....
####.
...##
#.##.
.##.#
""",
        """\
####.
....#
##..#
.....
##...
""",
    ]
    s = parse_grid(example)
    for expected in ex_steps:
        s = step(s)
        assert s == parse_grid(expected)
    assert solve(example) == 2129920

    data = get_data(day=24, year=2019)
    print(solve(data))
