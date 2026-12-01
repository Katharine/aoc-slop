from aocd import get_data
from part1 import EXAMPLE, simulate


def solve(data: str) -> int:
    _, settled = simulate(data)
    return settled


if __name__ == "__main__":
    assert solve(EXAMPLE) == 29
    data = get_data(day=17, year=2018)
    print(solve(data))
