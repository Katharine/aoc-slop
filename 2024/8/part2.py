from collections import defaultdict
from itertools import combinations
from math import gcd
from aocd import get_data


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])

    antennas: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch != ".":
                antennas[ch].append((r, c))

    antinodes: set[tuple[int, int]] = set()
    for positions in antennas.values():
        for (r1, c1), (r2, c2) in combinations(positions, 2):
            dr = r2 - r1
            dc = c2 - c1
            g = gcd(dr, dc)
            sr = dr // g
            sc = dc // g

            r, c = r1, c1
            while 0 <= r < rows and 0 <= c < cols:
                antinodes.add((r, c))
                r += sr
                c += sc

            r, c = r1 - sr, c1 - sc
            while 0 <= r < rows and 0 <= c < cols:
                antinodes.add((r, c))
                r -= sr
                c -= sc

    return len(antinodes)


if __name__ == "__main__":
    data = get_data(day=8, year=2024)
    print(solve(data))
