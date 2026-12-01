from aocd import get_data

TRANS = str.maketrans("01", "10")


def dragon_step(a: str) -> str:
    b = a[::-1].translate(TRANS)
    return f"{a}0{b}"


def fill_disk(initial: str, length: int) -> str:
    data = initial
    while len(data) < length:
        data = dragon_step(data)
    return data[:length]


def checksum(data: str) -> str:
    cur = data
    while len(cur) % 2 == 0:
        cur = "".join(
            "1" if cur[i] == cur[i + 1] else "0"
            for i in range(0, len(cur), 2)
        )
    return cur


def solve(initial: str, disk_length: int = 272) -> str:
    return checksum(fill_disk(initial.strip(), disk_length))


def test() -> None:
    assert dragon_step("1") == "100"
    assert dragon_step("0") == "001"
    assert dragon_step("11111") == "11111000000"
    assert dragon_step("111100001010") == "1111000010100101011110000"
    assert checksum("110010110100") == "100"
    assert solve("10000", 20) == "01100"


if __name__ == "__main__":
    test()
    data = get_data(day=16, year=2016)
    print(solve(data, 272))
