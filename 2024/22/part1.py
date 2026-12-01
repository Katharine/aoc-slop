import numpy as np
from aocd import get_data

MASK = 0xFFFFFF


def next_secret(s):
    s = (s ^ (s << 6)) & MASK
    s = (s ^ (s >> 5)) & MASK
    s = (s ^ (s << 11)) & MASK
    return s


def solve(data: str) -> int:
    secrets = np.fromiter(
        (int(line) for line in data.splitlines() if line.strip()),
        dtype=np.uint64,
    )
    for _ in range(2000):
        secrets = (secrets ^ (secrets << np.uint64(6))) & np.uint64(MASK)
        secrets = (secrets ^ (secrets >> np.uint64(5))) & np.uint64(MASK)
        secrets = (secrets ^ (secrets << np.uint64(11))) & np.uint64(MASK)
    return int(secrets.sum())


def _test() -> None:
    s = 123
    expected_10 = [
        15887950,
        16495136,
        527345,
        704524,
        1553684,
        12683156,
        11100544,
        12249484,
        7753432,
        5908254,
    ]
    for exp in expected_10:
        s = next_secret(s)
        assert s == exp, f"expected {exp}, got {s}"

    example = "1\n10\n100\n2024\n"
    got = solve(example)
    assert got == 37327623, f"expected 37327623, got {got}"


if __name__ == "__main__":
    _test()
    data = get_data(day=22, year=2024)
    print(solve(data))
