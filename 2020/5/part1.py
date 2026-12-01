from aocd import get_data

TRANSLATION = str.maketrans("FBLR", "0101")


def seat_id(boarding_pass: str) -> int:
    return int(boarding_pass.strip().translate(TRANSLATION), 2)


def solve(data: str) -> int:
    return max(seat_id(line) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    assert seat_id("FBFBBFFRLR") == 357
    assert seat_id("BFFFBBFRRR") == 567
    assert seat_id("FFFBBBFRRR") == 119
    assert seat_id("BBFFBBFRLL") == 820
    assert solve("FBFBBFFRLR\nBFFFBBFRRR\nFFFBBBFRRR\nBBFFBBFRLL") == 820

    data = get_data(day=5, year=2020)
    print(solve(data))
