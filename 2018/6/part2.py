from aocd import get_data
import numpy as np


def solve(data: str, limit: int = 10000) -> int:
    coords = np.array(
        [[int(v) for v in line.split(",")] for line in data.strip().splitlines()],
        dtype=np.int64,
    )
    n = len(coords)
    min_x, min_y = coords.min(axis=0)
    max_x, max_y = coords.max(axis=0)
    margin = limit // n + 1

    xs = np.arange(min_x - margin, max_x + margin + 1, dtype=np.int64)
    ys = np.arange(min_y - margin, max_y + margin + 1, dtype=np.int64)

    fx = np.abs(xs[:, None] - coords[None, :, 0]).sum(axis=1)
    gy = np.abs(ys[:, None] - coords[None, :, 1]).sum(axis=1)

    assert fx[0] >= limit and fx[-1] >= limit
    assert gy[0] >= limit and gy[-1] >= limit

    # Keep only coordinates that could possibly satisfy fx + gy < limit
    fx = fx[fx < limit]
    gy = gy[gy < limit]

    return int(np.sum((fx[:, None] + gy[None, :]) < limit))


EXAMPLE = """\
1, 1
1, 6
8, 3
3, 4
5, 5
8, 9
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, limit=32) == 16, solve(EXAMPLE, limit=32)
    data = get_data(day=6, year=2018)
    print(solve(data, limit=10000))
