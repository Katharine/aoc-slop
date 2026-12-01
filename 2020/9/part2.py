from aocd import get_data


def find_invalid(nums: list[int], preamble: int = 25) -> int:
    for i in range(preamble, len(nums)):
        target = nums[i]
        window = set(nums[i - preamble : i])
        if not any(target - x != x and (target - x) in window for x in window):
            return target
    raise ValueError("No invalid number found")


def solve(data: str, preamble: int = 25) -> int:
    nums = [int(line) for line in data.splitlines() if line.strip()]
    target = find_invalid(nums, preamble=preamble)

    seen: dict[int, int] = {0: 0}
    prefix = 0
    for idx, val in enumerate(nums, start=1):
        prefix += val
        need = prefix - target
        if need in seen and idx - seen[need] >= 2:
            sub = nums[seen[need] : idx]
            assert len(sub) >= 2 and sum(sub) == target
            return min(sub) + max(sub)
        if prefix not in seen:
            seen[prefix] = idx

    raise ValueError("No contiguous range found")


if __name__ == "__main__":
    example = """35
20
15
25
47
40
62
55
65
95
102
117
150
182
127
219
299
277
309
576"""
    assert solve(example, preamble=5) == 62
    data = get_data(day=9, year=2020)
    print(solve(data))
