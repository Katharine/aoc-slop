from aocd import get_data


def solve(data: str, n: int = 1_000_000, moves: int = 10_000_000) -> int:
    cups = [int(c) for c in data.strip()]
    nxt = list(range(1, n + 2))
    for i in range(len(cups) - 1):
        nxt[cups[i]] = cups[i + 1]
    if n > len(cups):
        nxt[cups[-1]] = len(cups) + 1
        nxt[n] = cups[0]
    else:
        nxt[cups[-1]] = cups[0]

    cur = cups[0]
    for _ in range(moves):
        p1 = nxt[cur]
        p2 = nxt[p1]
        p3 = nxt[p2]
        nxt[cur] = nxt[p3]

        dest = cur - 1 if cur > 1 else n
        while dest == p1 or dest == p2 or dest == p3:
            dest = dest - 1 if dest > 1 else n

        nxt[p3] = nxt[dest]
        nxt[dest] = p1
        cur = nxt[cur]

    a = nxt[1]
    b = nxt[a]
    return a * b


if __name__ == "__main__":
    assert solve("389125467") == 149245887792
    data = get_data(day=23, year=2020)
    print(solve(data))
