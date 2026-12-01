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


def solve(key: str) -> int:
    key = key.strip()
    total = 0
    for row in range(128):
        h = knot_hash_bytes(f"{key}-{row}")
        total += sum(b.bit_count() for b in h)
    return total


def _test() -> None:
    expected_8x8 = [
        "##.#.#..",
        ".#.#.#.#",
        "....#.#.",
        "#.#.##.#",
        ".##.#...",
        "##..#..#",
        ".#...#..",
        "##.#.##.",
    ]
    for r, exp in enumerate(expected_8x8):
        b0 = knot_hash_bytes(f"flqrgnkx-{r}")[0]
        got = "".join("#" if (b0 >> (7 - c)) & 1 else "." for c in range(8))
        assert got == exp, f"row {r}: {got} != {exp}"
    assert solve("flqrgnkx") == 8108


if __name__ == "__main__":
    _test()
    data = get_data(day=14, year=2017)
    print(solve(data))
