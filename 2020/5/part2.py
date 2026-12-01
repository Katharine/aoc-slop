from aocd import get_data

TRANSLATION = str.maketrans("FBLR", "0101")


def seat_id(boarding_pass: str) -> int:
    return int(boarding_pass.strip().translate(TRANSLATION), 2)


def solve(data: str) -> int:
    ids = {seat_id(line) for line in data.splitlines() if line.strip()}
    missing = [
        s
        for s in range(min(ids) + 1, max(ids))
        if s not in ids and (s - 1) in ids and (s + 1) in ids
    ]
    assert len(missing) == 1, f"Expected 1 missing seat, got {missing}"
    return missing[0]


if __name__ == "__main__":
    # Sanity test: IDs 4 (0000000100), 5 (0000000101), 7 (0000000111) -> missing 6
    assert solve("FFFFFFFRLL\nFFFFFFFRLR\nFFFFFFFRRR") == 6

    data = get_data(day=5, year=2020)
    print(solve(data))
