from aocd import get_data


def solve(data: str) -> int:
    s = data.strip()
    n = len(s)
    half = n // 2
    return sum(int(s[i]) for i in range(n) if s[i] == s[(i + half) % n])


if __name__ == "__main__":
    assert solve("1212") == 6
    assert solve("1221") == 0
    assert solve("123425") == 4
    assert solve("123123") == 12
    assert solve("12131415") == 4
    print(solve(get_data(day=1, year=2017)))
