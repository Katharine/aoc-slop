import numpy as np
from aocd import get_data

MASK = np.uint64(0xFFFFFF)
NUM_KEYS = 19**4


def solve(data: str) -> int:
    secrets = np.fromiter(
        (int(line) for line in data.splitlines() if line.strip()),
        dtype=np.uint64,
    )
    n = secrets.shape[0]
    prices = np.empty((2001, n), dtype=np.int16)
    prices[0] = (secrets % np.uint64(10)).astype(np.int16)

    for t in range(1, 2001):
        secrets = (secrets ^ (secrets << np.uint64(6))) & MASK
        secrets = (secrets ^ (secrets >> np.uint64(5))) & MASK
        secrets = (secrets ^ (secrets << np.uint64(11))) & MASK
        prices[t] = (secrets % np.uint64(10)).astype(np.int16)

    diffs = (prices[1:] - prices[:-1] + 9).astype(np.int32)
    keys = (
        ((diffs[:-3] * 19 + diffs[1:-2]) * 19 + diffs[2:-1]) * 19 + diffs[3:]
    ).T.copy()
    sell_prices = prices[4:].T.copy()

    totals = np.zeros(NUM_KEYS, dtype=np.int64)
    for b in range(n):
        u, first_idx = np.unique(keys[b], return_index=True)
        totals[u] += sell_prices[b, first_idx]

    return int(totals.max())


def _test() -> None:
    example = "1\n2\n3\n2024\n"
    got = solve(example)
    assert got == 23, f"expected 23, got {got}"


if __name__ == "__main__":
    _test()
    data = get_data(day=22, year=2024)
    print(solve(data))
