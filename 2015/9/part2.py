from itertools import permutations
from aocd import get_data


def parse(data: str) -> tuple[list[str], dict[tuple[str, str], int]]:
    cities: set[str] = set()
    dist: dict[tuple[str, str], int] = {}
    for line in data.strip().splitlines():
        left, d_str = line.split(" = ")
        a, b = left.split(" to ")
        d = int(d_str)
        cities.add(a)
        cities.add(b)
        dist[(a, b)] = d
        dist[(b, a)] = d
    return sorted(cities), dist


def solve(data: str) -> int:
    cities, dist = parse(data)
    return max(
        sum(dist[(p[i], p[i + 1])] for i in range(len(p) - 1))
        for p in permutations(cities)
    )


if __name__ == "__main__":
    example = """London to Dublin = 464
London to Belfast = 518
Dublin to Belfast = 141"""
    assert solve(example) == 982, f"Expected 982, got {solve(example)}"

    data = get_data(day=9, year=2015)
    print(solve(data))
