from aocd import get_data

TRANS = str.maketrans("01", "10")


def fill_disk(initial: str, length: int) -> str:
    data = initial
    while len(data) < length:
        data = f"{data}0{data[::-1].translate(TRANS)}"
    return data[:length]


def fast_checksum(data: str) -> str:
    n = len(data)
    # Largest power of 2 dividing n
    chunk_size = n & -n
    if chunk_size == 1:
        return data
    # For any k >= 1 reduction steps, a chunk of 2^k bits reduces to
    # '1' iff the number of '1's in the chunk is even, else '0'.
    return "".join(
        "1" if data.count("1", i, i + chunk_size) % 2 == 0 else "0"
        for i in range(0, n, chunk_size)
    )


def solve(initial: str, disk_length: int = 35651584) -> str:
    return fast_checksum(fill_disk(initial.strip(), disk_length))


def test() -> None:
    assert fast_checksum("110010110100") == "100"
    assert solve("10000", 20) == "01100"
    assert solve("10001110011110000", 272) == "10010101010011101"


if __name__ == "__main__":
    test()
    data = get_data(day=16, year=2016)
    print(solve(data, 35651584))
