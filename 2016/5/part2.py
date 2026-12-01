import hashlib
import itertools
import multiprocessing
from aocd import get_data

HEX_CHARS = "0123456789abcdef"


def _scan_chunk(args: tuple[bytes, int, int]) -> list[tuple[int, str]]:
    prefix, start, end = args
    base = hashlib.md5(prefix)
    hits: list[tuple[int, str]] = []
    for i in range(start, end):
        h = base.copy()
        h.update(str(i).encode())
        d = h.digest()
        if d[0] == 0 and d[1] == 0 and d[2] < 8:
            hits.append((d[2], HEX_CHARS[d[3] >> 4]))
    return hits


def solve(door_id: str) -> str:
    prefix = door_id.strip().encode()
    password: list[str | None] = [None] * 8
    filled = 0
    chunk_size = 500_000
    tasks = ((prefix, start, start + chunk_size) for start in itertools.count(0, chunk_size))
    with multiprocessing.Pool() as pool:
        for hits in pool.imap(_scan_chunk, tasks):
            for pos, ch in hits:
                if password[pos] is None:
                    password[pos] = ch
                    filled += 1
                    if filled == 8:
                        pool.terminate()
                        return "".join(c for c in password if c is not None)
    raise RuntimeError("Unreachable")


if __name__ == "__main__":
    assert solve("abc") == "05ace8e3"
    data = get_data(day=5, year=2016)
    print(solve(data))
