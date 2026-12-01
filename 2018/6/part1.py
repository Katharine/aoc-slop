from aocd import get_data
import numpy as np


def solve(data: str) -> int:
    coords = np.array(
        [[int(v) for v in line.split(",")] for line in data.strip().splitlines()],
        dtype=np.int32,
    )
    min_x, min_y = coords.min(axis=0)
    max_x, max_y = coords.max(axis=0)

    xs = np.arange(min_x, max_x + 1, dtype=np.int32)
    ys = np.arange(min_y, max_y + 1, dtype=np.int32)

    # Shape: (W, H, N)
    dx = np.abs(xs[:, None, None] - coords[None, None, :, 0])
    dy = np.abs(ys[None, :, None] - coords[None, None, :, 1])
    dist = dx + dy

    min_dist = dist.min(axis=2, keepdims=True)
    is_min = dist == min_dist
    unique_min = is_min.sum(axis=2) == 1
    owner = np.where(unique_min, dist.argmin(axis=2), -1)

    infinite = set()
    infinite.update(owner[0, :].tolist())
    infinite.update(owner[-1, :].tolist())
    infinite.update(owner[:, 0].tolist())
    infinite.update(owner[:, -1].tolist())
    infinite.discard(-1)

    best = 0
    for idx in range(len(coords)):
        if idx not in infinite:
            area = int(np.sum(owner == idx))
            if area > best:
                best = area
    return best


EXAMPLE = """\
1, 1
1, 6
8, 3
3, 4
5, 5
8, 9
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 17, solve(EXAMPLE)
    data = get_data(day=6, year=2018)
    print(solve(data))
