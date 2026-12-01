import re
from collections import deque
from aocd import get_data


def parse_line(line: str):
    diag = re.search(r"\[([.#]+)\]", line).group(1)
    target = 0
    for i, ch in enumerate(diag):
        if ch == "#":
            target |= 1 << i
    buttons = []
    for m in re.finditer(r"\(([\d,]+)\)", line):
        mask = 0
        for idx in m.group(1).split(","):
            mask |= 1 << int(idx)
        buttons.append(mask)
    return len(diag), target, buttons


def min_presses_bfs(target: int, buttons: list[int]) -> int:
    if target == 0:
        return 0
    dist = {0: 0}
    q = deque([0])
    while q:
        cur = q.popleft()
        d = dist[cur] + 1
        for b in buttons:
            nxt = cur ^ b
            if nxt == target:
                return d
            if nxt not in dist:
                dist[nxt] = d
                q.append(nxt)
    raise ValueError("No solution found")


def solve(data: str) -> int:
    total = 0
    for line in data.strip().splitlines():
        if not line.strip():
            continue
        _, target, buttons = parse_line(line)
        total += min_presses_bfs(target, buttons)
    return total


if __name__ == "__main__":
    example = """\
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""
    ex_ans = solve(example)
    assert ex_ans == 7, f"Expected 7, got {ex_ans}"
    data = get_data(day=10, year=2025)
    print(solve(data))
