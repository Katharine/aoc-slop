import re
from aocd import get_data

FACTOR_A = 16807
FACTOR_B = 48271
MOD = 2147483647
MASK = 0xFFFF


def parse_input(data: str) -> tuple[int, int]:
    nums = [int(m) for m in re.findall(r"\d+", data)]
    return nums[0], nums[1]


def solve(start_a: int, start_b: int, pairs: int = 5_000_000) -> int:
    a = start_a
    b = start_b
    fa = FACTOR_A
    fb = FACTOR_B
    mod = MOD
    mask = MASK
    count = 0
    for _ in range(pairs):
        a = (a * fa) % mod
        while a & 3:
            a = (a * fa) % mod
        b = (b * fb) % mod
        while b & 7:
            b = (b * fb) % mod
        if (a & mask) == (b & mask):
            count += 1
    return count


if __name__ == "__main__":
    assert solve(65, 8921, 1055) == 0
    assert solve(65, 8921, 1056) == 1
    assert solve(65, 8921, 5_000_000) == 309
    data = get_data(day=15, year=2017)
    start_a, start_b = parse_input(data)
    print(solve(start_a, start_b))
