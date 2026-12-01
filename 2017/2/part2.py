from aocd import get_data


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        nums = sorted((int(x) for x in line.split()), reverse=True)
        if not nums:
            continue
        found = []
        for i, a in enumerate(nums):
            for b in nums[i + 1 :]:
                if a % b == 0:
                    found.append(a // b)
        assert len(found) == 1, f"Expected 1 divisible pair, found {found} in {nums}"
        total += found[0]
    return total


if __name__ == "__main__":
    example = """\
5 9 2 8
9 4 7 3
3 8 6 5"""
    assert solve(example) == 9

    data = get_data(day=2, year=2017)
    print(solve(data))
