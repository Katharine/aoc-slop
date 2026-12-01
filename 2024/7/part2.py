from aocd import get_data


def can_solve(target: int, nums: list[int], pows: list[int], idx: int) -> bool:
    if idx == 0:
        return target == nums[0]
    x = nums[idx]
    if target % x == 0 and can_solve(target // x, nums, pows, idx - 1):
        return True
    p = pows[idx]
    if target % p == x and target > x and can_solve(target // p, nums, pows, idx - 1):
        return True
    if target > x and can_solve(target - x, nums, pows, idx - 1):
        return True
    return False


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        lhs, rhs = line.split(":")
        target = int(lhs)
        tokens = rhs.split()
        nums = [int(v) for v in tokens]
        assert all(v > 0 and str(v) == tok for v, tok in zip(nums, tokens))
        pows = [10 ** len(tok) for tok in tokens]
        if can_solve(target, nums, pows, len(nums) - 1):
            total += target
    return total


if __name__ == "__main__":
    example = """\
190: 10 19
3267: 81 40 27
83: 17 5
156: 15 6
7290: 6 8 6 15
161011: 16 10 13
192: 17 8 14
21037: 9 7 18 13
292: 11 6 16 20
"""
    assert solve(example) == 11387, solve(example)
    data = get_data(day=7, year=2024)
    print(solve(data))
