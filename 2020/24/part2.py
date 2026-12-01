from collections import Counter

from aocd import get_data

from part1 import DIRS, get_black_tiles

OFFSETS = tuple(DIRS.values())


def step(black: set[tuple[int, int]]) -> set[tuple[int, int]]:
    counts: Counter[tuple[int, int]] = Counter()
    for q, r in black:
        for dq, dr in OFFSETS:
            counts[(q + dq, r + dr)] += 1
    return {
        pos
        for pos, cnt in counts.items()
        if cnt == 2 or (cnt == 1 and pos in black)
    }


def solve(data: str, days: int = 100) -> int:
    black = get_black_tiles(data)
    for _ in range(days):
        black = step(black)
    return len(black)


if __name__ == "__main__":
    example = """sesenwnenenewseeswwswswwnenewsewsw
neeenesenwnwwswnenewnwwsewnenwseswesw
seswneswswsenwwnwse
nwnwneseeswswnenewneswwnewseswneseene
swweswneswnenwsewnwneneseenw
eesenwseswswnenwswnwnwsewwnwsene
sewnenenenesenwsewnenwwwse
wenwwweseeeweswwwnwwe
wsweesenenewnwwnwsenewsenwwsesesenwne
neeswseenwwswnwswswnw
nenwswwsewswnenenewsenwsenwnesesenew
enewnwewneswsewnwswenweswnenwsenwsw
sweneswneswneneenwnewenewwneswswnese
swwesenesewenwneswnwwneseswwne
enesenwswwswneneswsenwnewswseenwsese
wnwnesenesenenwwnenwsewesewsesesew
nenewswnwewswnenesenwnesewesw
eneswnwswnwsenenwnwnwwseeswneewsenese
neswnwewnwnwseenwseesewsenwsweewe
wseweeenwnesenwwwswnew"""
    expected = {
        1: 15,
        2: 12,
        3: 25,
        4: 14,
        5: 23,
        6: 28,
        7: 41,
        8: 37,
        9: 49,
        10: 37,
        20: 132,
        30: 259,
        40: 406,
        50: 566,
        60: 788,
        70: 1106,
        80: 1373,
        90: 1844,
        100: 2208,
    }
    black = get_black_tiles(example)
    for day in range(1, 101):
        black = step(black)
        if day in expected:
            assert len(black) == expected[day], f"Day {day}: {len(black)} != {expected[day]}"

    data = get_data(day=24, year=2020)
    print(solve(data, 100))
