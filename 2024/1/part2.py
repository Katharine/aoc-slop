from collections import Counter

from aocd import get_data


def solve(data: str) -> int:
    left: list[int] = []
    right: list[int] = []
    for line in data.splitlines():
        if not line.strip():
            continue
        a, b = map(int, line.split())
        left.append(a)
        right.append(b)
    right_counts = Counter(right)
    return sum(a * right_counts[a] for a in left)


if __name__ == "__main__":
    example = """3   4
4   3
2   5
1   3
3   9
3   3"""
    assert solve(example) == 31
    data = get_data(day=1, year=2024)
    print(solve(data))
