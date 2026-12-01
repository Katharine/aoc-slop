from aocd import get_data


def solve(n: int) -> str:
    scores = bytearray([3, 7])
    e1 = 0
    e2 = 1
    target = n + 10
    while len(scores) < target:
        s = scores[e1] + scores[e2]
        if s >= 10:
            scores.append(1)
            scores.append(s - 10)
        else:
            scores.append(s)
        length = len(scores)
        e1 = (e1 + 1 + scores[e1]) % length
        e2 = (e2 + 1 + scores[e2]) % length
    return "".join(str(x) for x in scores[n:target])


if __name__ == "__main__":
    assert solve(9) == "5158916779"
    assert solve(5) == "0124515891"
    assert solve(18) == "9251071085"
    assert solve(2018) == "5941429882"

    data = get_data(day=14, year=2018).strip()
    print(solve(int(data)))
