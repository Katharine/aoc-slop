from aocd import get_data

from part1 import scramble


def unscramble(password: str, instructions: list[str]) -> str:
    s = list(password)
    n = len(s)
    for line in reversed(instructions):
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
            k = int(parts[2]) % n
            if k:
                if parts[1] == "left":
                    # Inverse of rotate left is rotate right
                    s = s[-k:] + s[:-k]
                else:
                    # Inverse of rotate right is rotate left
                    s = s[k:] + s[:k]
        elif parts[0] == "rotate" and parts[1] == "based":
            x = parts[6]
            cur_idx = s.index(x)
            matches = [
                orig
                for orig in range(n)
                if (orig + 1 + orig + (1 if orig >= 4 else 0)) % n == cur_idx
            ]
            assert len(matches) == 1, f"Ambiguous inverse for n={n}, cur_idx={cur_idx}: {matches}"
            orig = matches[0]
            k = (1 + orig + (1 if orig >= 4 else 0)) % n
            if k:
                # Inverse of right rotation by k is left rotation by k
                s = s[k:] + s[:k]
        elif parts[0] == "reverse":
            x, y = int(parts[2]), int(parts[4])
            assert x <= y
            s[x : y + 1] = reversed(s[x : y + 1])
        elif parts[0] == "move":
            x, y = int(parts[2]), int(parts[5])
            # Inverse of move X -> Y is move Y -> X
            ch = s.pop(y)
            s.insert(x, ch)
        else:
            raise ValueError(f"Unknown instruction: {line}")
    return "".join(s)


def solve(data: str, password: str = "fbgdceah") -> str:
    instructions = data.splitlines()
    result = unscramble(password, instructions)
    assert scramble(result, instructions) == password
    return result


if __name__ == "__main__":
    data = get_data(day=21, year=2016)
    instructions = data.splitlines()
    # Verify round-trip on Part 1
    assert unscramble(scramble("abcdefgh", instructions), instructions) == "abcdefgh"
    print(solve(data))
