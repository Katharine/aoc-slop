from pathlib import Path
import re


def parse_input(text: str) -> tuple[str, int, int]:
    seed = re.search(r"Seed:\s*(\S+)", text).group(1)
    start = int(re.search(r"Password start:\s*(\d+)", text).group(1))
    length = int(re.search(r"Password length:\s*(\d+)", text).group(1))
    return seed, start, length


def solve(text: str) -> str:
    seed, start, length = parse_input(text)
    s = list(seed)
    target_len = start - 1 + length
    step = 1
    while len(s) < target_len:
        chunk = s[step - 1 : 2 * step - 1]
        assert len(chunk) == step, f"Insufficient length at step {step}"
        s.extend(reversed(chunk))
        step += 1
    return "".join(s[start - 1 : target_len])


def main() -> None:
    example = """Seed: abcde
Password start: 60
Password length: 8
"""
    assert solve(example) == "dceacbed", f"Got {solve(example)}"

    from aocd import get_data

    data = get_data(day=8, year=2026)
    print(solve(data))


if __name__ == "__main__":
    main()
