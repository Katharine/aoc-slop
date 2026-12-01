from collections import deque

from aocd import get_data


def solve(n: int) -> int:
    p = 1
    while p * 3 <= n:
        p *= 3
    if n == p:
        return n
    if n <= 2 * p:
        return n - p
    return 2 * n - 3 * p


def _simulate_exact(n: int) -> int:
    elves = list(range(1, n + 1))
    idx = 0
    while len(elves) > 1:
        victim = (idx + len(elves) // 2) % len(elves)
        elves.pop(victim)
        if victim < idx:
            idx -= 1
        idx = (idx + 1) % len(elves)
    return elves[0]


def _simulate_fast(n: int) -> int:
    left = deque(range(1, n // 2 + 1))
    right = deque(range(n // 2 + 1, n + 1))
    while len(left) + len(right) > 1:
        right.popleft()
        right.append(left.popleft())
        if len(right) - len(left) > 1:
            left.append(right.popleft())
    return right[0]


if __name__ == "__main__":
    assert solve(5) == 2
    for i in range(1, 100):
        expected = _simulate_exact(i)
        assert solve(i) == expected, f"Formula mismatch at {i}"
        assert _simulate_fast(i) == expected, f"Fast sim mismatch at {i}"

    n = int(get_data(day=19, year=2016).strip())
    ans = solve(n)
    assert ans == _simulate_fast(n), f"Mismatch on puzzle input: {ans} vs {_simulate_fast(n)}"
    print(ans)
