from aocd import get_data


def solve(data: str) -> int:
    s = "".join(data.split())
    n = len(s)
    i = 0
    total = 0
    while i < n:
        if s[i] == "(":
            j = s.index(")", i)
            length_str, repeat_str = s[i + 1 : j].split("x")
            length = int(length_str)
            repeat = int(repeat_str)
            assert j + 1 + length <= n
            total += length * repeat
            i = j + 1 + length
        else:
            total += 1
            i += 1
    return total


if __name__ == "__main__":
    assert solve("ADVENT") == 6
    assert solve("A(1x5)BC") == 7
    assert solve("(3x3)XYZ") == 9
    assert solve("A(2x2)BCD(2x2)EFG") == 11
    assert solve("(6x1)(1x3)A") == 6
    assert solve("X(8x2)(3x3)ABCY") == 18

    raw = get_data(day=9, year=2016)
    print(solve(raw))
