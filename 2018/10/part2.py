from aocd import get_data
from part1 import EXAMPLE, find_min_time, parse


def solve(data: str) -> int:
    return find_min_time(parse(data))


def main() -> None:
    assert solve(EXAMPLE) == 3
    data = get_data(day=10, year=2018)
    print(solve(data))


if __name__ == "__main__":
    main()
