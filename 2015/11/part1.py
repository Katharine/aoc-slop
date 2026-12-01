from aocd import get_data

FORBIDDEN = frozenset("iol")


def has_straight(pw: str) -> bool:
    for i in range(len(pw) - 2):
        a, b, c = ord(pw[i]), ord(pw[i + 1]), ord(pw[i + 2])
        if b == a + 1 and c == b + 1:
            return True
    return False


def has_no_forbidden(pw: str) -> bool:
    return not any(ch in FORBIDDEN for ch in pw)


def has_two_pairs(pw: str) -> bool:
    pairs = set()
    i = 0
    while i < len(pw) - 1:
        if pw[i] == pw[i + 1]:
            pairs.add(pw[i])
            i += 2
        else:
            i += 1
    return len(pairs) >= 2


def is_valid(pw: str) -> bool:
    return has_no_forbidden(pw) and has_straight(pw) and has_two_pairs(pw)


def increment(pw: str) -> str:
    chars = list(pw)
    # If any forbidden character is present, skip directly past it
    for idx, ch in enumerate(chars):
        if ch in FORBIDDEN:
            chars[idx] = chr(ord(ch) + 1)
            for j in range(idx + 1, len(chars)):
                chars[j] = "a"
            return "".join(chars)

    i = len(chars) - 1
    while i >= 0:
        if chars[i] == "z":
            chars[i] = "a"
            i -= 1
        else:
            nxt = chr(ord(chars[i]) + 1)
            if nxt in FORBIDDEN:
                nxt = chr(ord(nxt) + 1)
                for j in range(i + 1, len(chars)):
                    chars[j] = "a"
            chars[i] = nxt
            break
    return "".join(chars)


def next_password(pw: str) -> str:
    pw = increment(pw)
    while not is_valid(pw):
        pw = increment(pw)
    return pw


def solve(data: str) -> str:
    return next_password(data.strip())


if __name__ == "__main__":
    assert has_straight("hijklmmn") and not has_no_forbidden("hijklmmn")
    assert has_two_pairs("abbceffg") and not has_straight("abbceffg")
    assert not has_two_pairs("abbcegjk")
    assert next_password("abcdefgh") == "abcdffaa"
    assert next_password("ghijklmn") == "ghjaabcc"

    data = get_data(day=11, year=2015)
    print(solve(data))
