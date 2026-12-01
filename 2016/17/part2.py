import hashlib
from aocd import get_data


def solve(passcode: str) -> int:
    base = passcode.strip().encode()
    stack = [(0, 0, b"")]
    longest = 0

    while stack:
        r, c, path = stack.pop()
        if r == 3 and c == 3:
            if len(path) > longest:
                longest = len(path)
            continue

        digest = hashlib.md5(base + path).digest()
        b0, b1 = digest[0], digest[1]

        if r > 0 and (b0 >> 4) >= 11:
            stack.append((r - 1, c, path + b"U"))
        if r < 3 and (b0 & 0xF) >= 11:
            stack.append((r + 1, c, path + b"D"))
        if c > 0 and (b1 >> 4) >= 11:
            stack.append((r, c - 1, path + b"L"))
        if c < 3 and (b1 & 0xF) >= 11:
            stack.append((r, c + 1, path + b"R"))

    return longest


if __name__ == "__main__":
    assert solve("ihgpwlah") == 370
    assert solve("kglvqrro") == 492
    assert solve("ulqzkmiv") == 830

    data = get_data(day=17, year=2016)
    print(solve(data))
