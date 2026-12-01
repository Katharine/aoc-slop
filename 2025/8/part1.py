from aocd import get_data


def parse(data: str) -> list[tuple[int, int, int]]:
    points = []
    for line in data.strip().splitlines():
        x, y, z = map(int, line.split(","))
        points.append((x, y, z))
    return points


def solve(data: str, num_connections: int = 1000) -> int:
    points = parse(data)
    n = len(points)

    pairs = []
    for i in range(n):
        x1, y1, z1 = points[i]
        for j in range(i + 1, n):
            x2, y2, z2 = points[j]
            dx = x1 - x2
            dy = y1 - y2
            dz = z1 - z2
            pairs.append((dx * dx + dy * dy + dz * dz, i, j))

    pairs.sort()

    parent = list(range(n))
    size = [1] * n

    def find(a: int) -> int:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a: int, b: int) -> bool:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        if size[ra] < size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]
        return True

    for _, i, j in pairs[:num_connections]:
        union(i, j)

    comp_sizes = sorted((size[i] for i in range(n) if parent[i] == i), reverse=True)
    return comp_sizes[0] * comp_sizes[1] * comp_sizes[2]


EXAMPLE = """162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689"""


if __name__ == "__main__":
    assert solve(EXAMPLE, 10) == 40
    data = get_data(day=8, year=2025)
    print(solve(data, 1000))
