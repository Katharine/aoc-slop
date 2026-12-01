from aocd import get_data

PAIRS = {"(": ")", "[": "]", "{": "}", "<": ">"}
POINTS = {")": 1, "]": 2, "}": 3, ">": 4}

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


def completion_scores(data: str) -> list[int]:
    scores = []
    for line in data.splitlines():
        if not line:
            continue
        stack = []
        corrupted = False
        for ch in line:
            if ch in PAIRS:
                stack.append(PAIRS[ch])
            else:
                if not stack or stack.pop() != ch:
                    corrupted = True
                    break
        if not corrupted and stack:
            score = 0
            for ch in reversed(stack):
                score = score * 5 + POINTS[ch]
            scores.append(score)
    return scores


def solve(data: str) -> int:
    scores = sorted(completion_scores(data))
    assert len(scores) % 2 == 1, f"Expected odd number of scores, got {len(scores)}"
    return scores[len(scores) // 2]


if __name__ == "__main__":
    assert completion_scores(EXAMPLE) == [288957, 5566, 1480781, 995444, 294]
    assert solve(EXAMPLE) == 288957
    data = get_data(day=10, year=2021)
    print(solve(data))
