from aocd import get_data


def scramble(password: str, instructions: list[str]) -> str:
    s = list(password)
    for line in instructions:
        parts = line.strip().split()
        if not parts:
            continue
        if parts[0] == "swap" and parts[1] == "position":
            x, y = int(parts[2]), int(parts[5])
            s[x], s[y] = s[y], s[x]
        elif parts[0] == "swap" and parts[1] == "letter":
            x, y = parts[2], parts[5]
            s = [y if c == x else (x if c == y else c) for c in s]
        elif parts[0] == "rotate" and parts[1] in ("left", "right"):
            k = int(parts[2]) % len(s)
            if k:
                if parts[1] == "left":
                    s = s[k:] + s[:k]
                else:
                    s = s[-k:] + s[:-k]
        elif parts[0] == "rotate" and parts[1] == "based":
            x = parts[6]
            idx = s.index(x)
            k = (1 + idx + (1 if idx >= 4 else 0)) % len(s)
            if k:
                s = s[-k:] + s[:-k]
        elif parts[0] == "reverse":
            x, y = int(parts[2]), int(parts[4])
            assert x <= y
            s[x : y + 1] = reversed(s[x : y + 1])
        elif parts[0] == "move":
            x, y = int(parts[2]), int(parts[5])
            ch = s.pop(x)
            s.insert(y, ch)
        else:
            raise ValueError(f"Unknown instruction: {line}")
    return "".join(s)


def solve(data: str, password: str = "abcdefgh") -> str:
    return scramble(password, data.splitlines())


if __name__ == "__main__":
    example = [
        ("swap position 4 with position 0", "ebcda"),
        ("swap letter d with letter b", "edcba"),
        ("reverse positions 0 through 4", "abcde"),
        ("rotate left 1 step", "bcdea"),
        ("move position 1 to position 4", "bdeac"),
        ("move position 3 to position 0", "abdec"),
        ("rotate based on position of letter b", "ecabd"),
        ("rotate based on position of letter d", "decab"),
    ]
    cur = "abcde"
    for instr, expected in example:
        cur = scramble(cur, [instr])
        assert cur == expected, f"{instr}: got {cur}, expected {expected}"
    assert scramble("abcde", [i for i, _ in example]) == "decab"

    data = get_data(day=21, year=2016)
    print(solve(data))
