from aocd import get_data

EXAMPLE = """\
00100
11110
10110
10111
10101
01111
00111
11100
10000
11001
00010
01010"""


def solve(data: str) -> int:
    lines = [line.strip() for line in data.splitlines() if line.strip()]
    n = len(lines)
    width = len(lines[0])
    gamma_bits = []
    epsilon_bits = []
    for i in range(width):
        ones = sum(1 for line in lines if line[i] == "1")
        zeros = n - ones
        assert ones != zeros, f"Tie at bit position {i}"
        if ones > zeros:
            gamma_bits.append("1")
            epsilon_bits.append("0")
        else:
            gamma_bits.append("0")
            epsilon_bits.append("1")
    gamma = int("".join(gamma_bits), 2)
    epsilon = int("".join(epsilon_bits), 2)
    return gamma * epsilon


if __name__ == "__main__":
    assert solve(EXAMPLE) == 198
    print(solve(get_data(day=3, year=2021)))
