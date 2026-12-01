from aocd import get_data


def solve(n: int) -> int:
    highest_power_of_two = 1 << (n.bit_length() - 1)
    return 2 * (n - highest_power_of_two) + 1


def _simulate(n: int) -> int:
    from collections import deque

    elves = deque(range(1, n + 1))
    while len(elves) > 1:
        elves.rotate(-1)
        elves.popleft()
    return elves[0]


if __name__ == "__main__":
    assert solve(5) == 3
    for i in range(1, 51):
        assert solve(i) == _simulate(i), f"Mismatch at {i}"

    n = int(get_data(day=19, year=2016).strip())
    print(solve(n))
