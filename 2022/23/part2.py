from aocd import get_data

STRIDE = 100_000


def parse(data: str) -> set[int]:
    elves = set()
    for r, line in enumerate(data.splitlines()):
        base = r * STRIDE
        for c, ch in enumerate(line):
            if ch == "#":
                elves.add(base + c)
    return elves


def solve(data: str) -> int:
    elves = parse(data)
    # 0=N, 1=S, 2=W, 3=E
    dir_offsets = (-STRIDE, STRIDE, -1, 1)
    round_num = 0

    while True:
        first_dir = round_num % 4
        order = (
            first_dir,
            (first_dir + 1) % 4,
            (first_dir + 2) % 4,
            (first_dir + 3) % 4,
        )
        round_num += 1

        proposals: dict[int, int | None] = {}
        for p in elves:
            nw = (p - STRIDE - 1) in elves
            n = (p - STRIDE) in elves
            ne = (p - STRIDE + 1) in elves
            w = (p - 1) in elves
            e = (p + 1) in elves
            sw = (p + STRIDE - 1) in elves
            s = (p + STRIDE) in elves
            se = (p + STRIDE + 1) in elves

            if not (nw or n or ne or w or e or sw or s or se):
                continue

            free = (
                not (nw or n or ne),
                not (sw or s or se),
                not (nw or w or sw),
                not (ne or e or se),
            )
            for d in order:
                if free[d]:
                    dest = p + dir_offsets[d]
                    if dest in proposals:
                        proposals[dest] = None
                    else:
                        proposals[dest] = p
                    break

        moved = False
        for dest, src in proposals.items():
            if src is not None:
                elves.remove(src)
                elves.add(dest)
                moved = True

        if not moved:
            return round_num


if __name__ == "__main__":
    small_example = """.....
..##.
..#..
.....
..##.
....."""
    assert solve(small_example) == 4, f"Expected 4, got {solve(small_example)}"

    example = """....#..
..###.#
#...#.#
.#...##
#.###..
##.#.##
.#..#.."""
    assert solve(example) == 20, f"Expected 20, got {solve(example)}"

    data = get_data(day=23, year=2022)
    print(solve(data))
