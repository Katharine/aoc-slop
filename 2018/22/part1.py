from aocd import get_data


def parse(text: str) -> tuple[int, tuple[int, int]]:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    depth = int(lines[0].split(":")[1].strip())
    tx, ty = map(int, lines[1].split(":")[1].strip().split(","))
    return depth, (tx, ty)


def solve(text: str) -> int:
    depth, (tx, ty) = parse(text)
    erosion = [[0] * (tx + 1) for _ in range(ty + 1)]
    total_risk = 0
    for y in range(ty + 1):
        for x in range(tx + 1):
            if (x == 0 and y == 0) or (x == tx and y == ty):
                geo = 0
            elif y == 0:
                geo = x * 16807
            elif x == 0:
                geo = y * 48271
            else:
                geo = erosion[y][x - 1] * erosion[y - 1][x]
            e = (geo + depth) % 20183
            erosion[y][x] = e
            total_risk += e % 3
    return total_risk


if __name__ == "__main__":
    example = "depth: 510\ntarget: 10,10\n"
    assert solve(example) == 114, f"Expected 114, got {solve(example)}"
    data = get_data(day=22, year=2018)
    print(solve(data))
