from aocd import get_data


def min_period(barcode: str) -> int:
    n = len(barcode)
    if n == 0:
        return 0
    for p in range(1, n + 1):
        ok = True
        for r in range(p):
            seen = None
            for i in range(r, n, p):
                c = barcode[i]
                if c != "?":
                    if seen is None:
                        seen = c
                    elif seen != c:
                        ok = False
                        break
            if not ok:
                break
        if ok:
            return p
    return n


def solve(data: str) -> int:
    return sum(min_period(line.strip()) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    example = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
    assert [min_period(line) for line in example.splitlines()] == [3, 2, 5, 4, 1, 1]
    assert solve(example) == 16

    data = get_data(day=4, year=2026)
    print(solve(data))
