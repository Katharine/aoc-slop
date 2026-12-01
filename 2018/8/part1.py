import sys
from aocd import get_data

sys.setrecursionlimit(100000)


def solve(data: str) -> int:
    nums = list(map(int, data.split()))
    idx = 0

    def parse() -> int:
        nonlocal idx
        num_children = nums[idx]
        num_meta = nums[idx + 1]
        idx += 2
        total = 0
        for _ in range(num_children):
            total += parse()
        total += sum(nums[idx : idx + num_meta])
        idx += num_meta
        return total

    ans = parse()
    assert idx == len(nums), f"Unconsumed numbers: {idx} != {len(nums)}"
    return ans


if __name__ == "__main__":
    example = "2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2"
    assert solve(example) == 138, solve(example)
    data = get_data(day=8, year=2018)
    print(solve(data))
