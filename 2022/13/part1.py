import json
from aocd import get_data


def compare(left, right):
    if isinstance(left, int) and isinstance(right, int):
        if left < right:
            return -1
        if left > right:
            return 1
        return 0
    if isinstance(left, int):
        left = [left]
    elif isinstance(right, int):
        right = [right]
    for a, b in zip(left, right):
        res = compare(a, b)
        if res != 0:
            return res
    if len(left) < len(right):
        return -1
    if len(left) > len(right):
        return 1
    return 0


def solve(data: str) -> int:
    pairs = data.strip().split("\n\n")
    total = 0
    for idx, pair in enumerate(pairs, start=1):
        left_str, right_str = pair.splitlines()
        left = json.loads(left_str)
        right = json.loads(right_str)
        if compare(left, right) < 0:
            total += idx
    return total


EXAMPLE = """[1,1,3,1,1]
[1,1,5,1,1]

[[1],[2,3,4]]
[[1],4]

[9]
[[8,7,6]]

[[4,4],4,4]
[[4,4],4,4,4]

[7,7,7,7]
[7,7,7]

[]
[3]

[[[]]]
[[]]

[1,[2,[3,[4,[5,6,7]]]],8,9]
[1,[2,[3,[4,[5,6,0]]]],8,9]
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 13
    data = get_data(day=13, year=2022)
    print(solve(data))
