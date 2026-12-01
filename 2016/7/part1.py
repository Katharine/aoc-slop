import re
from aocd import get_data


def has_abba(s: str) -> bool:
    for i in range(len(s) - 3):
        if s[i] == s[i + 3] and s[i + 1] == s[i + 2] and s[i] != s[i + 1]:
            return True
    return False


def supports_tls(ip: str) -> bool:
    parts = re.split(r"[\[\]]", ip)
    supernets = parts[0::2]
    hypernets = parts[1::2]
    return any(has_abba(s) for s in supernets) and not any(
        has_abba(h) for h in hypernets
    )


def solve(data: str) -> int:
    return sum(1 for line in data.splitlines() if line and supports_tls(line))


if __name__ == "__main__":
    assert supports_tls("abba[mnop]qrst") is True
    assert supports_tls("abcd[bddb]xyyx") is False
    assert supports_tls("aaaa[qwer]tyui") is False
    assert supports_tls("ioxxoj[asdfgh]zxcvbn") is True

    data = get_data(day=7, year=2016)
    print(solve(data))
