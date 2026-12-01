from aocd import get_data


def fft_phase(digits: list[int]) -> list[int]:
    n = len(digits)
    prefix = [0] * (n + 1)
    s = 0
    for idx, d in enumerate(digits):
        s += d
        prefix[idx + 1] = s

    out = [0] * n
    for i in range(n):
        p = i + 1
        step = 4 * p
        total = 0
        for start in range(i, n, step):
            end = start + p
            if end > n:
                end = n
            total += prefix[end] - prefix[start]
        for start in range(i + 2 * p, n, step):
            end = start + p
            if end > n:
                end = n
            total -= prefix[end] - prefix[start]
        out[i] = abs(total) % 10
    return out


def solve(data: str, phases: int = 100) -> str:
    digits = [int(c) for c in data.strip()]
    for _ in range(phases):
        digits = fft_phase(digits)
    return "".join(str(d) for d in digits[:8])


def main() -> None:
    data = get_data(day=16, year=2019)
    print(solve(data))


if __name__ == "__main__":
    main()
