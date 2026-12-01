from aocd import get_data

OPP = {"A": 0, "B": 1, "C": 2}
OUTCOME = {"X": (-1, 0), "Y": (0, 3), "Z": (1, 6)}


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        opp_ch, out_ch = line.split()
        opp = OPP[opp_ch]
        delta, outcome_score = OUTCOME[out_ch]
        me = (opp + delta) % 3
        shape_score = me + 1
        total += shape_score + outcome_score
    return total


if __name__ == "__main__":
    example = "A Y\nB X\nC Z\n"
    assert solve(example) == 12, f"Expected 12, got {solve(example)}"
    data = get_data(day=2, year=2022)
    print(solve(data))
