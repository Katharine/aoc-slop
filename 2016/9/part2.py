from aocd import get_data


def decompressed_length(s: str, start: int, end: int) -> int:
    total = 0
    i = start
    while i < end:
        if s[i] == "(":
            j = s.index(")", i, end)
            length_str, repeat_str = s[i + 1 : j].split("x")
            length = int(length_str)
            repeat = int(repeat_str)
            sub_start = j + 1
            sub_end = sub_start + length
            assert sub_end <= end, f"Marker at {i} overflows [{start}, {end})"
            total += decompressed_length(s, sub_start, sub_end) * repeat
            i = sub_end
        else:
            total += 1
            i += 1
    return total


def solve(data: str) -> int:
    s = "".join(data.split())
    return decompressed_length(s, 0, len(s))


if __name__ == "__main__":
    assert solve("(3x3)XYZ") == 9
    assert solve("X(8x2)(3x3)ABCY") == 20
    assert solve("(27x12)(20x12)(13x14)(7x10)(1x12)A") == 241920
    assert solve("(25x3)(3x3)ABC(2x3)XY(5x2)PQRSTX(18x9)(3x2)TWO(5x7)SEVEN") == 445

    raw = get_data(day=9, year=2016)
    print(solve(raw))
