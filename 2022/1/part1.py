from aocd import get_data


def solve(data: str) -> int:
    groups = data.strip().split("\n\n")
    return max(sum(int(line) for line in group.splitlines() if line.strip()) for group in groups)


if __name__ == "__main__":
    example = """1000
2000
3000

4000

5000
6000

7000
8000
9000

10000
"""
    assert solve(example) == 24000
    data = get_data(day=1, year=2022)
    print(solve(data))
