from aocd import get_data

DECRYPTION_KEY = 811589153
ROUNDS = 10


def solve(data: str) -> int:
    nums = [int(line) * DECRYPTION_KEY for line in data.strip().splitlines()]
    n = len(nums)
    order = list(enumerate(nums))
    items = list(order)

    for _ in range(ROUNDS):
        for item in order:
            val = item[1]
            if val == 0:
                continue
            cur_idx = items.index(item)
            items.pop(cur_idx)
            new_idx = (cur_idx + val) % (n - 1)
            items.insert(new_idx, item)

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
    assert solve(example) == 1623178306, f"Expected 1623178306, got {solve(example)}"

    data = get_data(day=20, year=2022)
    print(solve(data))
