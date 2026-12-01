from math import prod

from aocd import get_data

from part1 import EXAMPLE, simulate


def solve(data: str) -> int:
    _, outputs = simulate(data)
    for bin_id in (0, 1, 2):
        assert len(outputs[bin_id]) == 1, f"Output {bin_id} has {outputs[bin_id]}"
    return prod(outputs[bin_id][0] for bin_id in (0, 1, 2))


if __name__ == "__main__":
    assert solve(EXAMPLE) == 30

    data = get_data(day=10, year=2016)
    print(solve(data))
