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
        children = [parse() for _ in range(num_children)]
        meta = nums[idx : idx + num_meta]
        idx += num_meta
        if num_children == 0:
            return sum(meta)
        return sum(children[m - 1] for m in meta if 1 <= m <= num_children)

    ans = parse()
    assert idx == len(nums), f"Unconsumed numbers: {idx} != {len(nums)}"
    return ans


if __name__ == "__main__":
    example = "2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2"
    assert solve(example) == 66, solve(example)
    assert solve("1 2 0 1 5 0 1") == 5
    data = get_data(day=8, year=2018)
    print(solve(data))
