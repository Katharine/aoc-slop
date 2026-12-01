from aocd import get_data


def solve(step: int, iterations: int = 50_000_000) -> int:
    pos = 0
    after_zero = 0
    v = 1
    while v <= iterations:
        if step > 0 and pos + step < v:
            k = (v - pos - 1) // step
            if v + k > iterations:
                break
            pos += k * (step + 1)
            v += k
        else:
            pos = (pos + step) % v + 1
            if pos == 1:
                after_zero = v
            v += 1
    return after_zero


def _solve_naive(step: int, iterations: int) -> int:
    pos = 0
    after_zero = 0
    for v in range(1, iterations + 1):
        pos = (pos + step) % v + 1
        if pos == 1:
            after_zero = v
    return after_zero


if __name__ == "__main__":
    # Verify against Part 1 example states (step=3):
    # after 1: 0 (1) -> 1
    # after 2: 0 (2) 1 -> 2
    # after 5: 0 (5) 2 4 3 1 -> 5
    # after 9: 0 (9) 5 7 2 4 3 8 6 1 -> 9
    assert solve(3, 1) == 1
    assert solve(3, 2) == 2
    assert solve(3, 4) == 2
    assert solve(3, 5) == 5
    assert solve(3, 9) == 9
    for test_step in (1, 3, 7, 354):
        for test_iters in (10, 2017, 100_000):
            assert solve(test_step, test_iters) == _solve_naive(test_step, test_iters)

    step = int(get_data(day=17, year=2017).strip())
    print(solve(step, 50_000_000))
