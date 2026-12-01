from aocd import get_data


def knot_hash_bytes(s: str) -> bytes:
    lengths = [ord(c) for c in s] + [17, 31, 73, 47, 23]
    nums = list(range(256))
    pos = 0
    skip = 0
    for _ in range(64):
        for length in lengths:
            for i in range(length // 2):
                a = (pos + i) % 256
                b = (pos + length - 1 - i) % 256
                nums[a], nums[b] = nums[b], nums[a]
            pos = (pos + length + skip) % 256
            skip += 1
    dense = []
    for i in range(0, 256, 16):
        x = 0
        for v in nums[i : i + 16]:
            x ^= v
        dense.append(x)
    return bytes(dense)


def build_grid(key: str) -> set[tuple[int, int]]:
    key = key.strip()
    used: set[tuple[int, int]] = set()
    for r in range(128):
        h = knot_hash_bytes(f"{key}-{r}")
        for byte_idx, b in enumerate(h):
            if b == 0:
                continue
            base_c = byte_idx * 8
            for bit in range(8):
                if (b >> (7 - bit)) & 1:
                    used.add((r, base_c + bit))
    return used


def solve(key: str) -> int:
    used = build_grid(key)
    regions = 0
    while used:
        regions += 1
        stack = [used.pop()]
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if (nr, nc) in used:
                    used.remove((nr, nc))
                    stack.append((nr, nc))
    return regions


def _test() -> None:
    assert solve("flqrgnkx") == 1242


if __name__ == "__main__":
    _test()
    data = get_data(day=14, year=2017)
    print(solve(data))
