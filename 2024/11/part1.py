from collections import Counter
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


def solve(data: str, blinks: int = 25) -> int:
    counts = Counter(int(x) for x in data.split())
    for _ in range(blinks):
        counts = blink_once(counts)
    return sum(counts.values())


if __name__ == "__main__":
    assert solve("0 1 10 99 999", 1) == 7
    assert solve("125 17", 6) == 22
    assert solve("125 17", 25) == 55312

    data = get_data(day=11, year=2024)
    print(solve(data, 25))
