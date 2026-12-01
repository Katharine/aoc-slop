from aocd import get_data


def solve(data: str) -> int:
    disk_map = data.strip()
    blocks: list[int] = []
    for i, ch in enumerate(disk_map):
        length = int(ch)
        if i % 2 == 0:
            blocks.extend([i // 2] * length)
        else:
            blocks.extend([-1] * length)

    left = 0
    right = len(blocks) - 1
    while left < right:
        while left < right and blocks[left] != -1:
            left += 1
        while left < right and blocks[right] == -1:
            right -= 1
        if left < right:
            blocks[left], blocks[right] = blocks[right], -1
            left += 1
            right -= 1

    return sum(pos * fid for pos, fid in enumerate(blocks) if fid != -1)


if __name__ == "__main__":
    assert solve("2333133121414131402") == 1928
    assert solve("12345") == 60
    assert solve("90909") == sum(pos * (pos // 9) for pos in range(27))

    data = get_data(day=9, year=2024)
    print(solve(data))
