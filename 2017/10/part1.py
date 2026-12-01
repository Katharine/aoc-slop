from aocd import get_data


def solve(data: str, size: int = 256) -> int:
    lengths = [int(x.strip()) for x in data.strip().split(",") if x.strip()]
    nums = list(range(size))
    pos = 0
    skip = 0

    for length in lengths:
        if length > size:
            raise ValueError(f"Invalid length {length} > {size}")
        for i in range(length // 2):
            a = (pos + i) % size
            b = (pos + length - 1 - i) % size
            nums[a], nums[b] = nums[b], nums[a]
        pos = (pos + length + skip) % size
        skip += 1

    return nums[0] * nums[1]


if __name__ == "__main__":
    assert solve("3, 4, 1, 5", size=5) == 12
    data = get_data(day=10, year=2017)
    print(solve(data))
