from aocd import get_data


def solve(data: str) -> int:
    s = data.strip()
    n = len(s)
    return sum(int(s[i]) for i in range(n) if s[i] == s[(i + 1) % n])


if __name__ == "__main__":
    assert solve("1122") == 3
    assert solve("1111") == 4
    assert solve("1234") == 0
    assert solve("91212129") == 9
    print(solve(get_data(day=1, year=2017)))
