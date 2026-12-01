from collections import Counter
import hashlib
import re

from aocd import get_data

TRIPLE_RE = re.compile(r"(.)\1\1")
QUINT_RE = re.compile(r"(.)\1\1\1\1")


def analyze_hash(digest: str) -> tuple[str | None, set[str]]:
    m = TRIPLE_RE.search(digest)
    triple = m.group(1) if m else None
    quints = set(QUINT_RE.findall(digest))
    return triple, quints


def hash_at(salt: str, index: int) -> str:
    return hashlib.md5(f"{salt}{index}".encode()).hexdigest()


def solve(salt: str, target_keys: int = 64) -> int:
    salt = salt.strip()
    cache: list[tuple[str | None, set[str]]] = [
        analyze_hash(hash_at(salt, i)) for i in range(1001)
    ]
    window_quints: Counter[str] = Counter()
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

        # Slide window from [i+1, i+1000] to [i+2, i+1001]
        for ch in cache[i + 1][1]:
            window_quints[ch] -= 1
        nxt = analyze_hash(hash_at(salt, i + 1001))
        cache.append(nxt)
        for ch in nxt[1]:
            window_quints[ch] += 1
        i += 1


if __name__ == "__main__":
    assert solve("abc", 1) == 39
    assert solve("abc", 2) == 92
    assert solve("abc", 64) == 22728

    data = get_data(day=14, year=2016)
    print(solve(data))
