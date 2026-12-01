from itertools import combinations
from aocd import get_data


def solve(data: str) -> str:
    ids = [line.strip() for line in data.splitlines() if line.strip()]
    for a, b in combinations(ids, 2):
        if len(a) != len(b):
            continue
        diffs = [i for i, (ca, cb) in enumerate(zip(a, b)) if ca != cb]
        if len(diffs) == 1:
            idx = diffs[0]
            return a[:idx] + a[idx + 1 :]
    raise ValueError("No pair of box IDs differing by exactly one character found")


if __name__ == "__main__":
    example = "\n".join([
        "abcde",
        "fghij",
        "klmno",
        "pqrst",
        "fguij",
        "axcye",
        "wvxyz",
    ])
    assert solve(example) == "fgij", f"Expected 'fgij', got {solve(example)!r}"

    data = get_data(day=2, year=2018)
    print(solve(data))
