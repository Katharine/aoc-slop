import re
from aocd import get_data


def get_abas(sequences: list[str]) -> set[tuple[str, str]]:
    abas: set[tuple[str, str]] = set()
    for s in sequences:
        for i in range(len(s) - 2):
            if s[i] == s[i + 2] and s[i] != s[i + 1]:
                abas.add((s[i], s[i + 1]))
    return abas


def supports_ssl(ip: str) -> bool:
    parts = re.split(r"[\[\]]", ip)
    supernets = parts[0::2]
    hypernets = parts[1::2]
    super_abas = get_abas(supernets)
    hyper_babs = get_abas(hypernets)
    return any((b, a) in hyper_babs for a, b in super_abas)


def solve(data: str) -> int:
    return sum(1 for line in data.splitlines() if line and supports_ssl(line))


if __name__ == "__main__":
    assert supports_ssl("aba[bab]xyz") is True
    assert supports_ssl("xyx[xyx]xyx") is False
    assert supports_ssl("aaa[kek]eke") is True
    assert supports_ssl("zazbz[bzb]cdb") is True

    data = get_data(day=7, year=2016)
    print(solve(data))
