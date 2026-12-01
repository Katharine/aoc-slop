from aocd import get_data

PAIRS = {"(": ")", "[": "]", "{": "}", "<": ">"}
POINTS = {")": 3, "]": 57, "}": 1197, ">": 25137}

EXAMPLE = """\
[({(<(())[]>[[{[]{<()<>>
[(()[<>])]({[<{<<[]>>(
{([(<{}[<>[]}>{[]{[(<()>
(((({<>}<{<{<>}{[]{[]{}
[[<[([]))<([[{}[[()]]]
[{[{({}]{}}([{[{{{}}([]
{<[[]]>}<{[{[{[]{()[[[]
[<(<(<(<{}))><([]([]()
<{([([[(<>()){}]>(<<{{
<{([{{}}[<[[[<>{}]]]>[]]
"""


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        if not line:
            continue
        stack = []
        for ch in line:
            if ch in PAIRS:
                stack.append(PAIRS[ch])
            else:
                if not stack or stack.pop() != ch:
                    total += POINTS[ch]
                    break
    return total


if __name__ == "__main__":
    assert solve(EXAMPLE) == 26397, f"Expected 26397, got {solve(EXAMPLE)}"
    data = get_data(day=10, year=2021)
    print(solve(data))
