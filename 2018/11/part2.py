import numpy as np
from aocd import get_data


def build_sat(serial: int, size: int = 300) -> np.ndarray:
    x = np.arange(1, size + 1, dtype=np.int64)[None, :]
    y = np.arange(1, size + 1, dtype=np.int64)[:, None]
    rack_id = x + 10
    grid = ((rack_id * y + serial) * rack_id // 100) % 10 - 5
    sat = np.zeros((size + 1, size + 1), dtype=np.int64)
    sat[1:, 1:] = grid.cumsum(axis=0).cumsum(axis=1)
    return sat


def best_any_square(serial: int, size: int = 300) -> tuple[int, int, int, int]:
    sat = build_sat(serial, size)
    best_total = -10**9
    best_x = 1
    best_y = 1
    best_k = 1
    for k in range(1, size + 1):
        totals = sat[k:, k:] - sat[:-k, k:] - sat[k:, :-k] + sat[:-k, :-k]
        idx = int(np.argmax(totals))
        y0, x0 = divmod(idx, totals.shape[1])
        total = int(totals[y0, x0])
        if total > best_total:
            best_total = total
            best_x = x0 + 1
            best_y = y0 + 1
            best_k = k
    return best_x, best_y, best_k, best_total


def solve(data: str) -> str:
    serial = int(data.strip())
    x, y, k, _ = best_any_square(serial)
    return f"{x},{y},{k}"


def _test() -> None:
    assert best_any_square(18) == (90, 269, 16, 113)
    assert best_any_square(42) == (232, 251, 12, 119)


if __name__ == "__main__":
    _test()
    data = get_data(day=11, year=2018)
    print(solve(data))
