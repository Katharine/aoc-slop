from aocd import get_data

ROCKS = (
    (0b0111100,),
    (0b0001000, 0b0011100, 0b0001000),
    (0b0011100, 0b0010000, 0b0010000),
    (0b0000100, 0b0000100, 0b0000100, 0b0000100),
    (0b0001100, 0b0001100),
)


def reachable_profile(chamber: list[int], highest: int) -> tuple[int, ...]:
    """Return exact reachable empty-cell bitmasks from row `highest` downward."""
    reach = 0b1111111
    profile = []
    y = highest
    while y >= 0:
        empty = (~chamber[y]) & 0b1111111
        reach &= empty
        if reach == 0:
            break
        while True:
            nxt = (reach | ((reach << 1) & 0b1111111) | (reach >> 1)) & empty
            if nxt == reach:
                break
            reach = nxt
        profile.append(reach)
        y -= 1
    return tuple(profile)


def solve(data: str, num_rocks: int = 1_000_000_000_000) -> int:
    jets = data.strip()
    n_jets = len(jets)
    jet_idx = 0

    chamber = [0b1111111]
    highest = 0

    seen: dict[tuple[int, int, tuple[int, ...]], tuple[int, int]] = {}
    heights = [0]  # heights[k] = tower height after k rocks have stopped

    for rock_num in range(num_rocks):
        state = (rock_num % 5, jet_idx, reachable_profile(chamber, highest))
        if state in seen:
            prev_rock_num, prev_highest = seen[state]
            cycle_len = rock_num - prev_rock_num
            cycle_height = highest - prev_highest
            remaining = num_rocks - rock_num
            num_cycles, rem = divmod(remaining, cycle_len)
            return highest + num_cycles * cycle_height + (heights[prev_rock_num + rem] - prev_highest)
        seen[state] = (rock_num, highest)

        rock = ROCKS[rock_num % 5]
        y = highest + 4
        needed = y + len(rock)
        if len(chamber) < needed:
            chamber.extend([0] * (needed - len(chamber)))

        while True:
            jet = jets[jet_idx]
            jet_idx += 1
            if jet_idx == n_jets:
                jet_idx = 0

            if jet == "<":
                if not any((r & 1) or ((r >> 1) & chamber[y + dy]) for dy, r in enumerate(rock)):
                    rock = tuple(r >> 1 for r in rock)
            else:
                if not any((r & 64) or ((r << 1) & chamber[y + dy]) for dy, r in enumerate(rock)):
                    rock = tuple(r << 1 for r in rock)

            if any(r & chamber[y - 1 + dy] for dy, r in enumerate(rock)):
                for dy, r in enumerate(rock):
                    chamber[y + dy] |= r
                top = y + len(rock) - 1
                if top > highest:
                    highest = top
                break
            y -= 1

        heights.append(highest)

    return highest


if __name__ == "__main__":
    example = ">>><<><>><<<>><>>><<<>>><<<><<<>><>><<>>"
    assert solve(example, 2022) == 3068
    ex_p2 = solve(example, 1_000_000_000_000)
    assert ex_p2 == 1514285714288, f"Expected 1514285714288, got {ex_p2}"

    data = get_data(day=17, year=2022)
    assert solve(data, 2022) == 3161
    print(solve(data, 1_000_000_000_000))
