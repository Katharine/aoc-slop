from aocd import get_data

COLORS = "roygbv"
INDEX = {c: i for i, c in enumerate(COLORS)}


def solve(program: str) -> int:
    pos = 0
    total = 0
    for ch in program.strip():
        target = INDEX[ch]
        dist = (target - pos) % 6
        if dist == 0:
            dist = 6
        total += dist
        pos = target
    return total


if __name__ == "__main__":
    assert solve("obbvb") == 16
    assert solve("roygbv") == 11
    assert solve("vbgyor") == 30
    assert solve("vvvvvv") == 35

    data = get_data(day=2, year=2026)
    print(solve(data))
