from aocd import get_data


def solve(pattern: str) -> int:
    target = bytes(int(c) for c in pattern)
    m = len(target)
    scores = bytearray([3, 7])
    e1 = 0
    e2 = 1

    # Run a few steps with modulo until length >= 11 so subtraction wraparound is always exact
    while len(scores) < 11:
        s1 = scores[e1]
        s2 = scores[e2]
        s = s1 + s2
        if s >= 10:
            scores.append(1)
            scores.append(s - 10)
        else:
            scores.append(s)
        length = len(scores)
        e1 = (e1 + 1 + s1) % length
        e2 = (e2 + 1 + s2) % length

    idx = scores.find(target)
    if idx != -1:
        return idx

    append = scores.append
    length = len(scores)
    prev_len = length
    chunk = 4096

    while True:
        stop = length + chunk
        while length < stop:
            s1 = scores[e1]
            s2 = scores[e2]
            s = s1 + s2
            if s >= 10:
                append(1)
                append(s - 10)
                length += 2
            else:
                append(s)
                length += 1
            e1 += 1 + s1
            if e1 >= length:
                e1 -= length
            e2 += 1 + s2
            if e2 >= length:
                e2 -= length

        idx = scores.find(target, max(0, prev_len - m + 1))
        if idx != -1:
            return idx
        prev_len = length
        if chunk < 1_000_000:
            chunk *= 4


if __name__ == "__main__":
    assert solve("51589") == 9
    assert solve("01245") == 5
    assert solve("92510") == 18
    assert solve("59414") == 2018

    data = get_data(day=14, year=2018).strip()
    print(solve(data))
