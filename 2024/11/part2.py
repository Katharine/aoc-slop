from collections import Counter
from functools import cache
from aocd import get_data


def blink_once(counts: Counter[int]) -> Counter[int]:
    nxt: Counter[int] = Counter()
    for stone, n in counts.items():
        if stone == 0:
            nxt[1] += n
        else:
            s = str(stone)
            if len(s) % 2 == 0:
                mid = len(s) // 2
                nxt[int(s[:mid])] += n
                nxt[int(s[mid:])] += n
            else:
                nxt[stone * 2024] += n
    return nxt


def solve(data: str, blinks: int = 75) -> int:
    counts = Counter(int(x) for x in data.split())
    for _ in range(blinks):
        counts = blink_once(counts)
    return sum(counts.values())


@cache
def count_stone(stone: int, blinks: int) -> int:
    if blinks == 0:
        return 1
    if stone == 0:
        return count_stone(1, blinks - 1)
    s = str(stone)
    if len(s) % 2 == 0:
        mid = len(s) // 2
        return count_stone(int(s[:mid]), blinks - 1) + count_stone(int(s[mid:]), blinks - 1)
    return count_stone(stone * 2024, blinks - 1)


if __name__ == "__main__":
    assert solve("125 17", 6) == 22
    assert solve("125 17", 25) == 55312

    data = get_data(day=11, year=2024)
    ans = solve(data, 75)
    ans_rec = sum(count_stone(int(x), 75) for x in data.split())
    assert ans == ans_rec
    print(ans)
