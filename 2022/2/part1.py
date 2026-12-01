from aocd import get_data

OPP = {"A": 0, "B": 1, "C": 2}
ME = {"X": 0, "Y": 1, "Z": 2}


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        opp_ch, me_ch = line.split()
        opp = OPP[opp_ch]
        me = ME[me_ch]
        shape_score = me + 1
        diff = (me - opp) % 3
        outcome_score = 3 if diff == 0 else (6 if diff == 1 else 0)
        total += shape_score + outcome_score
    return total


if __name__ == "__main__":
    example = "A Y\nB X\nC Z\n"
    assert solve(example) == 15, f"Expected 15, got {solve(example)}"
    data = get_data(day=2, year=2022)
    print(solve(data))
