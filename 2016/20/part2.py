from aocd import get_data

MAX_IP = 4294967295


def parse_ranges(text: str) -> list[tuple[int, int]]:
    ranges = []
    for line in text.strip().splitlines():
        lo_s, hi_s = line.strip().split("-")
        lo, hi = int(lo_s), int(hi_s)
        assert lo <= hi
        ranges.append((lo, hi))
    return ranges


def solve(text: str, max_ip: int = MAX_IP) -> int:
    ranges = sorted(parse_ranges(text))
    merged: list[tuple[int, int]] = []
    for lo, hi in ranges:
        if hi < 0 or lo > max_ip:
            continue
        lo = max(lo, 0)
        hi = min(hi, max_ip)
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))

    blocked = sum(hi - lo + 1 for lo, hi in merged)
    return (max_ip + 1) - blocked


if __name__ == "__main__":
    example = """\
5-8
0-2
4-7
"""
    assert solve(example, max_ip=9) == 2
    assert solve("1-2\n3-4\n", max_ip=5) == 2  # 0 and 5
    assert solve("0-5\n2-3\n", max_ip=5) == 0

    data = get_data(day=20, year=2016)
    print(solve(data))
