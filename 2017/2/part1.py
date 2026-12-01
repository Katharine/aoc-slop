from aocd import get_data


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        nums = [int(x) for x in line.split()]
        if nums:
            total += max(nums) - min(nums)
    return total


if __name__ == "__main__":
    example = """\
5 1 9 5
7 5 3
2 4 6 8"""
    assert solve(example) == 18

    data = get_data(day=2, year=2017)
    print(solve(data))
