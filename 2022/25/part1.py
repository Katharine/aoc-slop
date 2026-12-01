from aocd import get_data

SNAFU_TO_DEC = {"=": -2, "-": -1, "0": 0, "1": 1, "2": 2}
DEC_TO_SNAFU = {-2: "=", -1: "-", 0: "0", 1: "1", 2: "2"}


def snafu_to_int(s: str) -> int:
    val = 0
    for ch in s.strip():
        val = val * 5 + SNAFU_TO_DEC[ch]
    return val


def int_to_snafu(n: int) -> str:
    if n == 0:
        return "0"
    digits = []
    while n != 0:
        n, r = divmod(n + 2, 5)
        digits.append(DEC_TO_SNAFU[r - 2])
    return "".join(reversed(digits))


def solve(data: str) -> str:
    total = sum(snafu_to_int(line) for line in data.splitlines() if line.strip())
    return int_to_snafu(total)


if __name__ == "__main__":
    # Verify brochure examples
    brochure = [
        (1, "1"),
        (2, "2"),
        (3, "1="),
        (4, "1-"),
        (5, "10"),
        (6, "11"),
        (7, "12"),
        (8, "2="),
        (9, "2-"),
        (10, "20"),
        (15, "1=0"),
        (20, "1-0"),
        (976, "2=-01"),
        (2022, "1=11-2"),
        (12345, "1-0---0"),
        (314159265, "1121-1110-1=0"),
    ]
    for dec, snafu in brochure:
        assert snafu_to_int(snafu) == dec, (snafu, dec)
        assert int_to_snafu(dec) == snafu, (dec, snafu)

    example_lines = [
        ("1=-0-2", 1747),
        ("12111", 906),
        ("2=0=", 198),
        ("21", 11),
        ("2=01", 201),
        ("111", 31),
        ("20012", 1257),
        ("112", 32),
        ("1=-1=", 353),
        ("1-12", 107),
        ("12", 7),
        ("1=", 3),
        ("122", 37),
    ]
    for snafu, dec in example_lines:
        assert snafu_to_int(snafu) == dec
    example_input = "\n".join(s for s, _ in example_lines)
    assert solve(example_input) == "2=-1=0"

    data = get_data(day=25, year=2022)
    ans = solve(data)
    # Round-trip sanity check
    total = sum(snafu_to_int(line) for line in data.splitlines() if line.strip())
    assert snafu_to_int(ans) == total
    print(ans)
