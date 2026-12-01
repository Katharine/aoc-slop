from aocd import get_data

EXAMPLE = """\
seeds: 79 14 55 13

seed-to-soil map:
50 98 2
52 50 48

soil-to-fertilizer map:
0 15 37
37 52 2
39 0 15

fertilizer-to-water map:
49 53 8
0 11 42
42 0 7
57 7 4

water-to-light map:
88 18 7
18 25 70

light-to-temperature map:
45 77 23
81 45 19
68 64 13

temperature-to-humidity map:
0 69 1
1 0 69

humidity-to-location map:
60 56 37
56 93 4
"""


def parse(data: str):
    sections = data.strip().split("\n\n")
    nums = [int(x) for x in sections[0].split(":")[1].split()]
    seed_ranges = [(nums[i], nums[i] + nums[i + 1]) for i in range(0, len(nums), 2)]
    maps = []
    for sec in sections[1:]:
        rules = []
        for line in sec.splitlines()[1:]:
            dst, src, length = map(int, line.split())
            rules.append((src, src + length, dst - src))
        rules.sort()
        # Sanity check: source ranges within a map should not overlap
        for i in range(len(rules) - 1):
            assert rules[i][1] <= rules[i + 1][0], f"Overlapping rules: {rules[i]} vs {rules[i+1]}"
        maps.append(rules)
    return nums, seed_ranges, maps


def map_intervals(
    intervals: list[tuple[int, int]], rules: list[tuple[int, int, int]]
) -> list[tuple[int, int]]:
    out = []
    for lo, hi in intervals:
        for src, src_end, offset in rules:
            if src_end <= lo:
                continue
            if src >= hi:
                break
            if lo < src:
                out.append((lo, src))
                lo = src
            end = min(hi, src_end)
            out.append((lo + offset, end + offset))
            lo = end
            if lo >= hi:
                break
        if lo < hi:
            out.append((lo, hi))
    return out


def solve(data: str) -> int:
    _, intervals, maps = parse(data)
    for rules in maps:
        intervals = map_intervals(intervals, rules)
    return min(lo for lo, _ in intervals)


def verify_against_part1(data: str, expected_part1: int) -> None:
    nums, _, maps = parse(data)
    intervals = [(s, s + 1) for s in nums]
    for rules in maps:
        intervals = map_intervals(intervals, rules)
    ans = min(lo for lo, _ in intervals)
    assert ans == expected_part1, f"Part 1 cross-check failed: {ans} != {expected_part1}"


if __name__ == "__main__":
    assert solve(EXAMPLE) == 46, f"Expected 46, got {solve(EXAMPLE)}"
    verify_against_part1(EXAMPLE, 35)
    data = get_data(day=5, year=2023)
    verify_against_part1(data, 173706076)
    print(solve(data))
