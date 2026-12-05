import re
from aocd import get_data


def parse_buttons(text: str) -> list[str]:
    return re.findall(r"\[([^\]]+)\]", text.strip())


def apply_button(val: int, btn: str) -> int:
    if btn == "oct":
        return int(format(val, "o"))
    if btn == "bksp":
        return val // 10
    if btn.startswith("*"):
        return val * int(btn[1:])
    if btn.startswith("/"):
        return val // int(btn[1:])
    if "->" in btn:
        src, dst = btn.split("->", 1)
        return int(str(val).replace(src, dst))
    return int(str(val) + btn)


def solve(text: str, max_presses: int = 3) -> int:
    buttons = parse_buttons(text)
    reachable = {0}
    frontier = {0}
    for _ in range(max_presses):
        next_frontier = set()
        for v in frontier:
            for btn in buttons:
                nv = apply_button(v, btn)
                if nv not in reachable:
                    reachable.add(nv)
                    next_frontier.add(nv)
        frontier = next_frontier
    return sum(reachable)


if __name__ == "__main__":
    example = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert solve(example) == 4268, f"Expected 4268, got {solve(example)}"
    data = get_data(day=5, year=2026)
    print(solve(data))
