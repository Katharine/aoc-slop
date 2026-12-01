from itertools import cycle

from aocd import get_data


def solve(data: str) -> int:
    changes = [int(line.strip()) for line in data.splitlines() if line.strip()]
    freq = 0
    seen = {0}
    for delta in cycle(changes):
        freq += delta
        if freq in seen:
            return freq
        seen.add(freq)
    raise RuntimeError("Unreachable")


if __name__ == "__main__":
    assert solve("+1\n-2\n+3\n+1") == 2
    assert solve("+1\n-1") == 0
    assert solve("+3\n+3\n+4\n-2\n-4") == 10
    assert solve("-6\n+3\n+8\n+5\n-6") == 5
    assert solve("+7\n+7\n-2\n-7\n-4") == 14

    data = get_data(day=1, year=2018)
    print(solve(data))
