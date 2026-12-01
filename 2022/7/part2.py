from aocd import get_data
from part1 import EXAMPLE, parse_dir_sizes


TOTAL_DISK = 70_000_000
REQUIRED_UNUSED = 30_000_000


def solve(text: str) -> int:
    sizes = parse_dir_sizes(text)
    used = sizes[()]
    unused = TOTAL_DISK - used
    needed = REQUIRED_UNUSED - unused
    return min(s for s in sizes.values() if s >= needed)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 24933642
    data = get_data(day=7, year=2022)
    print(solve(data))
