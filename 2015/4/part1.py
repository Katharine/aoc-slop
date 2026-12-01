import hashlib
from itertools import count

from aocd import get_data


def solve(secret_key: str) -> int:
    key = secret_key.strip().encode()
    md5 = hashlib.md5
    for n in count(1):
        digest = md5(key + str(n).encode()).digest()
        if digest[0] == 0 and digest[1] == 0 and digest[2] < 16:
            return n
    raise RuntimeError("Unreachable")


if __name__ == "__main__":
    assert solve("abcdef") == 609043
    assert solve("pqrstuv") == 1048970
    data = get_data(day=4, year=2015)
    print(solve(data))
