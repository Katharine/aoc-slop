from aocd import get_data


def solve(data: str, moves: int = 100) -> str:
    cups = [int(c) for c in data.strip()]
    n = len(cups)
    nxt = [0] * (n + 1)
    for i in range(n):
        nxt[cups[i]] = cups[(i + 1) % n]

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

    res = []
    c = nxt[1]
    while c != 1:
        res.append(str(c))
        c = nxt[c]
    return "".join(res)


if __name__ == "__main__":
    assert solve("389125467", 10) == "92658374"
    assert solve("389125467", 100) == "67384529"
    data = get_data(day=23, year=2020)
    print(solve(data, 100))
