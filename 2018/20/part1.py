from collections import defaultdict, deque
from aocd import get_data

DIRS = {
    "N": (0, -1),
    "S": (0, 1),
    "E": (1, 0),
    "W": (-1, 0),
}


def build_distances(regex: str) -> dict[tuple[int, int], int]:
    regex = regex.strip()
    assert regex[0] == "^" and regex[-1] == "$"

    adj: dict[tuple[int, int], set[tuple[int, int]]] = defaultdict(set)
    current: set[tuple[int, int]] = {(0, 0)}
    stack: list[tuple[set[tuple[int, int]], set[tuple[int, int]]]] = []

    for ch in regex[1:-1]:
        if ch in DIRS:
            dx, dy = DIRS[ch]
            nxt: set[tuple[int, int]] = set()
            for x, y in current:
                nx, ny = x + dx, y + dy
                adj[(x, y)].add((nx, ny))
                adj[(nx, ny)].add((x, y))
                nxt.add((nx, ny))
            current = nxt
        elif ch == "(":
            stack.append((current, set()))
        elif ch == "|":
            starts, ends = stack[-1]
            ends.update(current)
            current = set(starts)
        elif ch == ")":
            starts, ends = stack.pop()
            ends.update(current)
            current = ends
        else:
            raise ValueError(f"Unexpected char: {ch!r}")

    assert not stack

    dist: dict[tuple[int, int], int] = {(0, 0): 0}
    q = deque([(0, 0)])
    while q:
        pos = q.popleft()
        d = dist[pos]
        for nb in adj[pos]:
            if nb not in dist:
                dist[nb] = d + 1
                q.append(nb)

    return dist


def solve(data: str) -> int:
    dist = build_distances(data)
    return max(dist.values())


if __name__ == "__main__":
    examples = [
        ("^WNE$", 3),
        ("^ENWWW(NEEE|SSE(EE|N))$", 10),
        ("^ENNWSWW(NEWS|)SSSEEN(WNSE|)EE(SWEN|)NNN$", 18),
        ("^ESSWWN(E|NNENN(EESS(WNSE|)SSS|WWWSSSSE(SW|NNNE)))$", 23),
        ("^WSSEESWWWNW(S|NENNEEEENN(ESSSSW(NWSW|SSEN)|WSWWN(E|WWS(E|SS))))$", 31),
        ("^N(E|W)N$", 3),
    ]
    for ex, expected in examples:
        got = solve(ex)
        assert got == expected, f"{ex}: expected {expected}, got {got}"

    data = get_data(day=20, year=2018)
    print(solve(data))
