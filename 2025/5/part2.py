from aocd import get_data


def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not ranges:
        return []
    sorted_ranges = sorted(ranges)
    merged = [sorted_ranges[0]]
    for start, end in sorted_ranges[1:]:
        prev_start, prev_end = merged[-1]
        if start <= prev_end + 1:
            merged[-1] = (prev_start, max(prev_end, end))
        else:
            merged.append((start, end))
    return merged


def solve(data: str) -> int:
    ranges_section = data.strip().split("\n\n")[0]
    ranges = []
    for line in ranges_section.splitlines():
        a, b = line.split("-")
        ranges.append((int(a), int(b)))

    merged = merge_ranges(ranges)
    return sum(end - start + 1 for start, end in merged)


EXAMPLE = """\
3-5
10-14
16-20
12-18

1
5
8
11
17
32
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 14, f"Expected 14, got {solve(EXAMPLE)}"
    data = get_data(day=5, year=2025)
    print(solve(data))
