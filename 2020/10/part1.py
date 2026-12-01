from collections import Counter
from aocd import get_data


def solve(data: str) -> int:
    adapters = sorted(int(line) for line in data.strip().splitlines())
    chain = [0] + adapters + [adapters[-1] + 3]
    diffs = Counter(b - a for a, b in zip(chain, chain[1:]))
    assert set(diffs).issubset({1, 2, 3}), f"Unexpected diffs: {diffs}"
    return diffs[1] * diffs[3]


if __name__ == "__main__":
    ex1 = """16
10
15
5
1
11
7
19
6
12
4"""
    assert solve(ex1) == 7 * 5

    ex2 = """28
33
18
42
31
14
46
20
48
47
24
23
49
45
19
38
39
11
1
32
25
35
8
17
7
9
4
2
34
10
3"""
    assert solve(ex2) == 22 * 10

    print(solve(get_data(day=10, year=2020)))
