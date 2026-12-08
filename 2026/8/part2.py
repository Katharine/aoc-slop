import math
import re


def parse_input(text: str) -> tuple[str, int, int]:
    seed = re.search(r"Seed:\s*(\S+)", text).group(1)
    start = int(re.search(r"Password start:\s*(\d+)", text).group(1))
    length = int(re.search(r"Password length:\s*(\d+)", text).group(1))
    return seed, start, length


def char_at(seed: str, idx: int) -> str:
    n_seed = len(seed)
    while idx >= n_seed:
        offset = idx - n_seed
        step = (math.isqrt(8 * offset + 1) + 1) // 2
        k = offset - step * (step - 1) // 2
        idx = 2 * step - 2 - k
    return seed[idx]


def solve(text: str, extra_offset: int = 100_000_000_000_000) -> str:
    seed, start, length = parse_input(text)
    start += extra_offset
    return "".join(char_at(seed, start - 1 + j) for j in range(length))


def main() -> None:
    example = """Seed: abcde
Password start: 60
Password length: 8
"""
    assert solve(example, extra_offset=0) == "dceacbed"
    assert solve(example) == "edebcaac", f"Got {solve(example)}"

    from aocd import get_data

    data = get_data(day=8, year=2026)
    assert solve(data, extra_offset=0) == "sdpbwhcbpghcssbw"
    print(solve(data))


if __name__ == "__main__":
    main()
