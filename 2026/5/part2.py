import re
from collections import deque
from aocd import get_data


def parse_buttons(text: str) -> list[str]:
    return re.findall(r"\[([^\]]+)\]", text.strip())


def apply_button(val: int, btn: str) -> int:
    if btn == "oct":
        nv = int(format(val, "o"))
    elif btn == "bksp":
        nv = val // 10
    elif btn.startswith("*"):
        nv = val * int(btn[1:])
    elif btn.startswith("/"):
        nv = val // int(btn[1:])
    elif "->" in btn:
        src, dst = btn.split("->", 1)
        nv = int(str(val).replace(src, dst))
    else:
        nv = int(str(val) + btn)
    return val if nv > 9999 else nv


def solve(text: str) -> int:
    buttons = parse_buttons(text)
    reachable = {0}
    queue = deque([0])
    while queue:
        v = queue.popleft()
        for btn in buttons:
            nv = apply_button(v, btn)
            if nv not in reachable:
                reachable.add(nv)
                queue.append(nv)
    return sum(reachable)


if __name__ == "__main__":
    example = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert solve(example) == 35332647, f"Expected 35332647, got {solve(example)}"
    data = get_data(day=5, year=2026)
    print(solve(data))
