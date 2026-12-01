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
    seeds = [int(x) for x in sections[0].split(":")[1].split()]
    maps = []
    for sec in sections[1:]:
        ranges = []
        for line in sec.splitlines()[1:]:
            dst, src, length = map(int, line.split())
            ranges.append((dst, src, length))
        maps.append(ranges)
    return seeds, maps


def map_value(val: int, ranges: list[tuple[int, int, int]]) -> int:
    for dst, src, length in ranges:
        if src <= val < src + length:
            return dst + (val - src)
    return val


def solve(data: str) -> int:
    seeds, maps = parse(data)
    best = None
    for seed in seeds:
        val = seed
        for m in maps:
            val = map_value(val, m)
        if best is None or val < best:
            best = val
    return best


if __name__ == "__main__":
    assert solve(EXAMPLE) == 35, f"Expected 35, got {solve(EXAMPLE)}"
    data = get_data(day=5, year=2023)
    print(solve(data))
