from math import lcm

from aocd import get_data


def parse(data: str) -> list[tuple[int, int]]:
    layers = []
    for line in data.strip().splitlines():
        depth_s, range_s = line.split(":")
        layers.append((int(depth_s.strip()), int(range_s.strip())))
    return layers


def solve(data: str) -> int:
    constraints = sorted(
        ((depth, 1 if rng == 1 else 2 * (rng - 1)) for depth, rng in parse(data)),
        key=lambda x: x[1],
    )

    mod = 1
    valid = [0]
    remaining: list[tuple[int, int]] = []

    for depth, period in constraints:
        new_mod = lcm(mod, period)
        if new_mod <= 100_000:
            valid = [
                base + r
                for base in range(0, new_mod, mod)
                for r in valid
                if (base + r + depth) % period != 0
            ]
            mod = new_mod
        else:
            remaining.append((depth, period))

    if not valid:
        raise ValueError("No valid delay exists")

    base = 0
    while True:
        for r in valid:
            delay = base + r
            if all((delay + d) % p != 0 for d, p in remaining):
                return delay
        base += mod


EXAMPLE = """\
0: 3
1: 2
4: 4
6: 4
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 10
    data = get_data(day=13, year=2017)
    ans = solve(data)
    # Sanity check against all constraints
    for depth, rng in parse(data):
        period = 1 if rng == 1 else 2 * (rng - 1)
        assert (ans + depth) % period != 0
    print(ans)
