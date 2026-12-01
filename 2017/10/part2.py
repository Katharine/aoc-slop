from functools import reduce
from operator import xor

from aocd import get_data

SUFFIX = [17, 31, 73, 47, 23]


def knot_hash(text: str) -> str:
    lengths = [ord(ch) for ch in text.strip()] + SUFFIX
    size = 256
    nums = list(range(size))
    pos = 0
    skip = 0

    for _ in range(64):
        for length in lengths:
            for i in range(length // 2):
                a = (pos + i) % size
                b = (pos + length - 1 - i) % size
                nums[a], nums[b] = nums[b], nums[a]
            pos = (pos + length + skip) % size
            skip += 1

    dense = [reduce(xor, nums[i : i + 16]) for i in range(0, size, 16)]
    return "".join(f"{val:02x}" for val in dense)


def solve(data: str) -> str:
    return knot_hash(data)


if __name__ == "__main__":
    assert knot_hash("") == "a2582a3a0e66e6e86e3812dcb672a272"
    assert knot_hash("AoC 2017") == "33efeb34ea91902bb2f59c9920caa6cd"
    assert knot_hash("1,2,3") == "3efbe78a8d82f29979031a4aa0b16a9d"
    assert knot_hash("1,2,4") == "63960835bcdc130f0b66d7ff4f6a5a8e"

    data = get_data(day=10, year=2017)
    print(solve(data))
