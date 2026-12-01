import numpy as np
from aocd import get_data


def solve(target: int) -> int:
    limit = (target + 9) // 10
    presents = np.zeros(limit + 1, dtype=np.int64)
    for elf in range(1, limit + 1):
        presents[elf::elf] += elf * 10
    return int(np.argmax(presents >= target))


if __name__ == "__main__":
    # Verify examples from puzzle description
    expected = {1: 10, 2: 30, 3: 40, 4: 70, 5: 60, 6: 120, 7: 80, 8: 150, 9: 130}
    test_presents = np.zeros(10, dtype=np.int64)
    for elf in range(1, 10):
        test_presents[elf::elf] += elf * 10
    for h, p in expected.items():
        assert test_presents[h] == p, f"House {h}: got {test_presents[h]}, expected {p}"
    assert solve(10) == 1
    assert solve(70) == 4
    assert solve(120) == 6
    assert solve(130) == 8
    assert solve(150) == 8

    target = int(get_data(day=20, year=2015).strip())
    print(solve(target))
