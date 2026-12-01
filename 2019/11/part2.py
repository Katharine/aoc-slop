import sys
from pathlib import Path
from aocd import get_data

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part1 import run_robot


def render(panels: dict[tuple[int, int], int]) -> str:
    white = {pos for pos, color in panels.items() if color == 1}
    if not white:
        return ""
    min_x = min(x for x, _ in white)
    max_x = max(x for x, _ in white)
    min_y = min(y for _, y in white)
    max_y = max(y for _, y in white)
    lines = []
    for y in range(min_y, max_y + 1):
        lines.append("".join("#" if (x, y) in white else " " for x in range(min_x, max_x + 1)))
    return "\n".join(lines)


def solve(data: str) -> str:
    program = [int(x) for x in data.strip().split(",")]
    panels = run_robot(program, start_color=1)
    return render(panels)


if __name__ == "__main__":
    data = get_data(day=11, year=2019)
    print(solve(data))
