import math
from aocd import get_data

MOD = 20201227
SUBJECT = 7


def find_loop_size(public_key: int, subject: int = SUBJECT, mod: int = MOD) -> int:
    """Find loop size using Baby-Step Giant-Step: subject^loop_size == public_key (mod)."""
    m = math.isqrt(mod) + 1
    table = {}
    val = 1
    for j in range(m):
        if val not in table:
            table[val] = j
        val = (val * subject) % mod

    factor = pow(subject, -m, mod)
    cur = public_key % mod
    for i in range(m + 1):
        if cur in table:
            return i * m + table[cur]
        cur = (cur * factor) % mod
    raise ValueError(f"Loop size not found for public key {public_key}")


def solve(data: str) -> int:
    pk1, pk2 = (int(line.strip()) for line in data.strip().splitlines())
    loop1 = find_loop_size(pk1)
    loop2 = find_loop_size(pk2)
    key1 = pow(pk2, loop1, MOD)
    key2 = pow(pk1, loop2, MOD)
    assert key1 == key2, f"Mismatch: {key1} != {key2}"
    return key1


if __name__ == "__main__":
    # Verify example from problem description
    assert find_loop_size(5764801) == 8
    assert find_loop_size(17807724) == 11
    assert solve("5764801\n17807724\n") == 14897079

    data = get_data(day=25, year=2020)
    print(solve(data))
