from aocd import get_data

EXAMPLE = """\
1721
979
366
299
675
1456
"""


def solve(data: str) -> int:
    nums = [int(line.strip()) for line in data.splitlines() if line.strip()]
    n = len(nums)
    for i in range(n):
        target = 2020 - nums[i]
        seen: set[int] = set()
        for j in range(i + 1, n):
            x = nums[j]
            complement = target - x
            if complement in seen:
                return nums[i] * x * complement
            seen.add(x)
    raise ValueError("No three entries sum to 2020")


if __name__ == "__main__":
    assert solve(EXAMPLE) == 241861950
    data = get_data(day=1, year=2020)
    print(solve(data))
