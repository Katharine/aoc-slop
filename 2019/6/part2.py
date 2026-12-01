from aocd import get_data

EXAMPLE = """COM)B
B)C
C)D
D)E
E)F
B)G
G)H
D)I
E)J
J)K
K)L
K)YOU
I)SAN"""


def solve(data: str) -> int:
    parent: dict[str, str] = {}
    for line in data.strip().splitlines():
        p, c = line.strip().split(")")
        parent[c] = p

    dist_from_you: dict[str, int] = {}
    curr: str | None = parent["YOU"]
    steps = 0
    while curr is not None:
        dist_from_you[curr] = steps
        curr = parent.get(curr)
        steps += 1

    curr = parent["SAN"]
    steps = 0
    while curr is not None:
        if curr in dist_from_you:
            return dist_from_you[curr] + steps
        curr = parent.get(curr)
        steps += 1

    raise ValueError("No common ancestor found between YOU and SAN")


if __name__ == "__main__":
    assert solve(EXAMPLE) == 4
    data = get_data(day=6, year=2019)
    print(solve(data))
