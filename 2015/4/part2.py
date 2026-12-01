import hashlib
from itertools import count

from aocd import get_data


def solve(secret_key: str) -> int:
    key = secret_key.strip().encode()
    md5 = hashlib.md5
    for n in count(1):
        digest = md5(key + str(n).encode()).digest()
        if digest[0] == 0 and digest[1] == 0 and digest[2] == 0:
            return n
    raise RuntimeError("Unreachable")


if __name__ == "__main__":
    data = get_data(day=4, year=2015)
    ans = solve(data)
    assert hashlib.md5(f"{data.strip()}{ans}".encode()).hexdigest().startswith("000000")
    print(ans)
