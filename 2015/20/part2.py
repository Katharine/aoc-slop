import numpy as np
from aocd import get_data


def solve(target: int) -> int:
    limit = (target + 10) // 11
    presents = np.zeros(limit + 1, dtype=np.int64)
    for elf in range(1, limit + 1):
        presents[elf : 50 * elf + 1 : elf] += elf * 11
    return int(np.argmax(presents >= target))


if __name__ == "__main__":
    # Verify boundary behavior at 50 houses per elf
    test_limit = 60
    test_presents = np.zeros(test_limit + 1, dtype=np.int64)
    for elf in range(1, test_limit + 1):
        test_presents[elf : 50 * elf + 1 : elf] += elf * 11
    assert test_presents[1] == 11
    assert test_presents[4] == 11 * (1 + 2 + 4)
    assert test_presents[50] == 11 * (1 + 2 + 5 + 10 + 25 + 50)
    assert test_presents[51] == 11 * (3 + 17 + 51)  # Elf 1 stops after house 50
    assert solve(11) == 1
    assert solve(77) == 4

    target = int(get_data(day=20, year=2015).strip())
    print(solve(target))
