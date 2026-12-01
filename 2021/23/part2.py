from aocd import get_data
from part1 import CHAR_TO_TYPE, solve

EXTRA_ROWS = (
    (CHAR_TO_TYPE["D"], CHAR_TO_TYPE["C"], CHAR_TO_TYPE["B"], CHAR_TO_TYPE["A"]),
    (CHAR_TO_TYPE["D"], CHAR_TO_TYPE["B"], CHAR_TO_TYPE["A"], CHAR_TO_TYPE["C"]),
)


def parse_part2(text: str) -> tuple[tuple[int, ...], ...]:
    room_rows = []
    for line in text.splitlines():
        chars = [c for c in line if c in CHAR_TO_TYPE]
        if len(chars) == 4:
            room_rows.append(tuple(CHAR_TO_TYPE[c] for c in chars))
    assert len(room_rows) == 2
    full_rows = [room_rows[0], EXTRA_ROWS[0], EXTRA_ROWS[1], room_rows[1]]
    return tuple(tuple(full_rows[d][r] for d in range(4)) for r in range(4))


def main() -> None:
    example = """#############
#...........#
###B#C#B#D###
  #A#D#C#A#
  #########
"""
    ex_ans = solve(parse_part2(example))
    assert ex_ans == 44169, f"Expected 44169, got {ex_ans}"

    data = get_data(day=23, year=2021)
    print(solve(parse_part2(data)))


if __name__ == "__main__":
    main()
