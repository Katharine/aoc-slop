from aocd import get_data

DIRS = {
    "e": (1, 0),
    "w": (-1, 0),
    "ne": (1, -1),
    "sw": (-1, 1),
    "nw": (0, -1),
    "se": (0, 1),
}


def parse_line(line: str) -> tuple[int, int]:
    q = r = 0
    i = 0
    n = len(line)
    while i < n:
        if line[i] in ("e", "w"):
            d = line[i]
            i += 1
        else:
            d = line[i : i + 2]
            i += 2
        dq, dr = DIRS[d]
        q += dq
        r += dr
    return q, r


def get_black_tiles(data: str) -> set[tuple[int, int]]:
    black: set[tuple[int, int]] = set()
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        pos = parse_line(line)
        if pos in black:
            black.remove(pos)
        else:
            black.add(pos)
    return black


def solve(data: str) -> int:
    return len(get_black_tiles(data))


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
    assert parse_line("esew") in DIRS.values()
    assert parse_line("nwwswee") == (0, 0)
    assert solve(example) == 10

    data = get_data(day=24, year=2020)
    print(solve(data))
