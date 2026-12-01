from binascii import hexlify
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import hashlib
import os
import re

from aocd import get_data

TRIPLE_RE = re.compile(r"(.)\1\1")
QUINT_RE = re.compile(r"(.)\1\1\1\1")


def stretched_hash(salt: str, index: int, stretches: int = 2016) -> str:
    md5 = hashlib.md5
    h = hexlify(md5(f"{salt}{index}".encode("ascii")).digest())
    for _ in range(stretches):
        h = hexlify(md5(h).digest())
    return h.decode("ascii")


def analyze_hash(digest: str) -> tuple[str | None, set[str]]:
    m = TRIPLE_RE.search(digest)
    triple = m.group(1) if m else None
    quints = set(QUINT_RE.findall(digest))
    return triple, quints


def _compute_batch(args: tuple[str, int, int, int]) -> list[tuple[str | None, set[str]]]:
    salt, start, end, stretches = args
    md5 = hashlib.md5
    out: list[tuple[str | None, set[str]]] = []
    for i in range(start, end):
        h = hexlify(md5(f"{salt}{i}".encode("ascii")).digest())
        for _ in range(stretches):
            h = hexlify(md5(h).digest())
        s = h.decode("ascii")
        m = TRIPLE_RE.search(s)
        triple = m.group(1) if m else None
        quints = set(QUINT_RE.findall(s))
        out.append((triple, quints))
    return out


def solve(salt: str, target_keys: int = 64, stretches: int = 2016) -> int:
    salt = salt.strip()
    workers = os.cpu_count() or 4
    chunk_size = 500
    batch_stride = workers * chunk_size

    cache: list[tuple[str | None, set[str]]] = []
    window_quints: Counter[str] = Counter()
    next_to_compute = 0

    with ProcessPoolExecutor(max_workers=workers) as pool:
        def ensure_up_to(limit_inclusive: int) -> None:
            nonlocal next_to_compute
            while next_to_compute <= limit_inclusive:
                tasks = [
                    (salt, next_to_compute + w * chunk_size, next_to_compute + (w + 1) * chunk_size, stretches)
                    for w in range(workers)
                ]
                for res in pool.map(_compute_batch, tasks):
                    cache.extend(res)
                next_to_compute += batch_stride

        ensure_up_to(1000)
        for i in range(1, 1001):
            for ch in cache[i][1]:
                window_quints[ch] += 1

        found = 0
        i = 0
        while True:
            triple, _ = cache[i]
            if triple is not None and window_quints[triple] > 0:
                found += 1
                if found == target_keys:
                    return i

            ensure_up_to(i + 1001)
            for ch in cache[i + 1][1]:
                window_quints[ch] -= 1
            for ch in cache[i + 1001][1]:
                window_quints[ch] += 1
            i += 1


if __name__ == "__main__":
    assert stretched_hash("abc", 0) == "a107ff634856bb300138cac6568c0f24"
    assert solve("abc", 1) == 10
    assert solve("abc", 64) == 22551

    data = get_data(day=14, year=2016)
    print(solve(data))
