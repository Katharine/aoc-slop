from aocd import get_data

# Each rock is a tuple of row bitmasks from bottom (dy=0) to top.
# Bit 0 is x=0 (left wall), bit 6 is x=6 (right wall).
# Initial x position has left edge at x=2.
ROCKS = (
    (0b0111100,),
    (0b0001000, 0b0011100, 0b0001000),
    (0b0011100, 0b0010000, 0b0010000),
    (0b0000100, 0b0000100, 0b0000100, 0b0000100),
    (0b0001100, 0b0001100),
)


def solve(data: str, num_rocks: int = 2022) -> int:
    jets = data.strip()
    n_jets = len(jets)
    jet_idx = 0

    # chamber[y] holds the 7-bit mask for row y; row 0 is the solid floor.
    chamber = [0b1111111]
    highest = 0

    for rock_num in range(num_rocks):
        rock = ROCKS[rock_num % 5]
        y = highest + 4
        # Ensure chamber list is tall enough to index up to y + len(rock)
        needed = y + len(rock)
        if len(chamber) < needed:
            chamber.extend([0] * (needed - len(chamber)))

        while True:
            jet = jets[jet_idx]
            jet_idx += 1
            if jet_idx == n_jets:
                jet_idx = 0

            # Horizontal push
            if jet == "<":
                if not any((r & 1) or ((r >> 1) & chamber[y + dy]) for dy, r in enumerate(rock)):
                    rock = tuple(r >> 1 for r in rock)
            else:
                if not any((r & 64) or ((r << 1) & chamber[y + dy]) for dy, r in enumerate(rock)):
                    rock = tuple(r << 1 for r in rock)

            # Downward fall
            if any(r & chamber[y - 1 + dy] for dy, r in enumerate(rock)):
                for dy, r in enumerate(rock):
                    chamber[y + dy] |= r
                top = y + len(rock) - 1
                if top > highest:
                    highest = top
                break
            y -= 1

    return highest


if __name__ == "__main__":
    example = ">>><<><>><<<>><>>><<<>>><<<><<<>><>><<>>"
    ex_ans = solve(example, 2022)
    assert ex_ans == 3068, f"Expected 3068, got {ex_ans}"
    data = get_data(day=17, year=2022)
    print(solve(data, 2022))
