from itertools import accumulate

from aocd import get_data


def solve(data: str, repeats: int = 10000, phases: int = 100) -> str:
    s = data.strip()
    offset = int(s[:7])
    digits = [int(c) for c in s]
    total_len = len(digits) * repeats
    if offset < total_len // 2:
        raise ValueError(f"Offset {offset} is not in the second half of length {total_len}")

    rem = total_len - offset
    full_copies, tail_len = divmod(rem, len(digits))
    suffix = digits[len(digits) - tail_len :] + digits * full_copies
    assert len(suffix) == rem

    rev = suffix[::-1]
    for _ in range(phases):
        rev = [x % 10 for x in accumulate(rev)]

    return "".join(str(d) for d in rev[-1:-9:-1])


def main() -> None:
    data = get_data(day=16, year=2019)
    print(solve(data))


if __name__ == "__main__":
    main()
