from aocd import get_data


def parse_points(raw: str) -> list[tuple[int, int, int, int]]:
    points: list[tuple[int, int, int, int]] = []
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        x, y, z, w = (int(v.strip()) for v in line.split(","))
        points.append((x, y, z, w))
    return points


def solve(raw: str) -> int:
    points = parse_points(raw)
    n = len(points)
    parent = list(range(n))
    rank = [0] * n

    def find(a: int) -> int:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra == rb:
            return
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1

    for i in range(n):
        x1, y1, z1, w1 = points[i]
        for j in range(i + 1, n):
            x2, y2, z2, w2 = points[j]
            if abs(x1 - x2) + abs(y1 - y2) + abs(z1 - z2) + abs(w1 - w2) <= 3:
                union(i, j)

    return len({find(i) for i in range(n)})


def run_examples() -> None:
    ex1 = """
 0,0,0,0
 3,0,0,0
 0,3,0,0
 0,0,3,0
 0,0,0,3
 0,0,0,6
 9,0,0,0
12,0,0,0
"""
    assert solve(ex1) == 2
    assert solve(ex1 + "\n6,0,0,0\n") == 1

    ex2 = """
-1,2,2,0
0,0,2,-2
0,0,0,-2
-1,2,0,0
-2,-2,-2,2
3,0,2,-1
-1,3,2,2
-1,0,-1,0
0,2,1,-2
3,0,0,0
"""
    assert solve(ex2) == 4

    ex3 = """
1,-1,0,1
2,0,-1,0
3,2,-1,0
0,0,3,1
0,0,-1,-1
2,3,-2,0
-2,2,0,0
2,-2,0,-1
1,-1,0,-1
3,2,0,2
"""
    assert solve(ex3) == 3

    ex4 = """
1,-1,-1,-2
-2,-2,0,1
0,2,1,3
-2,3,-2,1
0,2,3,-2
-1,-1,1,-2
0,-2,-1,0
-2,2,3,-1
1,2,2,0
-1,-2,0,-2
"""
    assert solve(ex4) == 8


if __name__ == "__main__":
    run_examples()
    data = get_data(day=25, year=2018)
    print(solve(data))
