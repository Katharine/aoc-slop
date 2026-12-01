from aocd import get_data


def parse_ranges(text: str) -> list[tuple[int, int]]:
    ranges = []
    for line in text.strip().splitlines():
        lo_s, hi_s = line.strip().split("-")
        lo, hi = int(lo_s), int(hi_s)
        assert lo <= hi
        ranges.append((lo, hi))
    return ranges


def solve(text: str) -> int:
    ranges = sorted(parse_ranges(text))
    candidate = 0
    for lo, hi in ranges:
        if lo > candidate:
            return candidate
        if hi + 1 > candidate:
            candidate = hi + 1
    return candidate


if __name__ == "__main__":
    example = """\
5-8
0-2
4-7
"""
    assert solve(example) == 3

    data = get_data(day=20, year=2016)
    print(solve(data))
