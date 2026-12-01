from aocd import get_data


def solve(data: str) -> int:
    adapters = sorted(int(line) for line in data.strip().splitlines())
    target = adapters[-1] + 3
    ways = {0: 1}
    for x in adapters + [target]:
        ways[x] = ways.get(x - 1, 0) + ways.get(x - 2, 0) + ways.get(x - 3, 0)
    return ways[target]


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
    assert solve(ex1) == 8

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
    assert solve(ex2) == 19208

    print(solve(get_data(day=10, year=2020)))
