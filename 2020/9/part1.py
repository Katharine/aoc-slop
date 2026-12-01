from aocd import get_data


def solve(data: str, preamble: int = 25) -> int:
    nums = [int(line) for line in data.splitlines() if line.strip()]
    for i in range(preamble, len(nums)):
        target = nums[i]
        window = set(nums[i - preamble : i])
        if not any(target - x != x and (target - x) in window for x in window):
            return target
    raise ValueError("No invalid number found")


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
    assert solve(example, preamble=5) == 127
    base_preamble = "\n".join(str(x) for x in range(1, 26))
    assert solve(base_preamble + "\n26\n49\n100", preamble=25) == 100
    assert solve(base_preamble + "\n50", preamble=25) == 50
    data = get_data(day=9, year=2020)
    print(solve(data))
