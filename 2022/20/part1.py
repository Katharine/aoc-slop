from aocd import get_data


def solve(data: str) -> int:
    nums = [int(line) for line in data.strip().splitlines()]
    n = len(nums)
    items = list(enumerate(nums))

    for orig_idx, val in enumerate(nums):
        if val == 0:
            continue
        cur_idx = items.index((orig_idx, val))
        items.pop(cur_idx)
        new_idx = (cur_idx + val) % (n - 1)
        items.insert(new_idx, (orig_idx, val))

    mixed = [val for _, val in items]
    zero_idx = mixed.index(0)
    return sum(mixed[(zero_idx + offset) % n] for offset in (1000, 2000, 3000))


if __name__ == "__main__":
    example = """1
2
-3
3
-2
0
4
"""
    assert solve(example) == 3, f"Expected 3, got {solve(example)}"

    data = get_data(day=20, year=2022)
    nums = [int(line) for line in data.strip().splitlines()]
    assert nums.count(0) == 1, f"Expected 1 zero, got {nums.count(0)}"
    print(solve(data))
