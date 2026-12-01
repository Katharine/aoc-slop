import re
from aocd import get_data


def solve(data: str) -> str:
    drawing, moves = data.split("\n\n")
    drawing_lines = drawing.splitlines()
    label_line = drawing_lines[-1]

    col_to_stack = {}
    stacks: dict[int, list[str]] = {}
    for m in re.finditer(r"\d+", label_line):
        num = int(m.group())
        col_to_stack[m.start()] = num
        stacks[num] = []

    for line in reversed(drawing_lines[:-1]):
        for col, num in col_to_stack.items():
            if col < len(line) and line[col].isalpha():
                stacks[num].append(line[col])

    for line in moves.splitlines():
        if not line.strip():
            continue
        m = re.match(r"move (\d+) from (\d+) to (\d+)", line)
        assert m is not None, f"Unexpected move line: {line!r}"
        count, src, dst = map(int, m.groups())
        if count:
            stacks[dst].extend(stacks[src][-count:])
            del stacks[src][-count:]

    return "".join(stacks[k][-1] for k in sorted(stacks))


EXAMPLE = """    [D]    
[N] [C]    
[Z] [M] [P]
 1   2   3 

move 1 from 2 to 1
move 3 from 1 to 3
move 2 from 2 to 1
move 1 from 1 to 2"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == "MCD", f"Example failed: {solve(EXAMPLE)}"
    print(solve(get_data(day=5, year=2022)))
