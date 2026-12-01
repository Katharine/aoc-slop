from aocd import get_data
from part1 import IntcodeComputer


DIRS = {
    "^": (0, -1),
    ">": (1, 0),
    "v": (0, 1),
    "<": (-1, 0),
}
TURN_LEFT = {
    (0, -1): (-1, 0),
    (-1, 0): (0, 1),
    (0, 1): (1, 0),
    (1, 0): (0, -1),
}
TURN_RIGHT = {v: k for k, v in TURN_LEFT.items()}


def trace_path(grid_str: str) -> list[str]:
    lines = [line for line in grid_str.splitlines() if line]
    h = len(lines)
    w = len(lines[0])
    scaffolds = set()
    pos = None
    d = None
    for y, line in enumerate(lines):
        for x, ch in enumerate(line):
            if ch in "#^v<>":
                scaffolds.add((x, y))
            if ch in DIRS:
                pos = (x, y)
                d = DIRS[ch]
    assert pos is not None and d is not None

    visited = {pos}
    tokens: list[str] = []

    while True:
        # Try moving forward first if possible
        nx, ny = pos[0] + d[0], pos[1] + d[1]
        if (nx, ny) not in scaffolds:
            ld = TURN_LEFT[d]
            rd = TURN_RIGHT[d]
            if (pos[0] + ld[0], pos[1] + ld[1]) in scaffolds:
                d = ld
                tokens.append("L")
            elif (pos[0] + rd[0], pos[1] + rd[1]) in scaffolds:
                d = rd
                tokens.append("R")
            else:
                break

        steps = 0
        while (pos[0] + d[0], pos[1] + d[1]) in scaffolds:
            pos = (pos[0] + d[0], pos[1] + d[1])
            visited.add(pos)
            steps += 1
        tokens.append(str(steps))

    assert visited == scaffolds, f"Missed {len(scaffolds - visited)} scaffold cells"
    return tokens


def compress_path(tokens: list[str]) -> tuple[str, list[str]]:
    n = len(tokens)
    names = ["A", "B", "C"]

    def backtrack(idx: int, funcs: list[tuple[str, ...]], main: list[str]):
        if len(main) > 10:  # 10 letters + 9 commas = 19 chars; 11 letters + 10 commas = 21 > 20
            return None
        if idx == n:
            return ",".join(main), [",".join(f) for f in funcs]

        # Try reusing an existing function
        for fi, f in enumerate(funcs):
            fl = len(f)
            if idx + fl <= n and tuple(tokens[idx : idx + fl]) == f:
                res = backtrack(idx + fl, funcs, main + [names[fi]])
                if res is not None:
                    return res

        # Try defining a new function
        if len(funcs) < 3:
            fi = len(funcs)
            cur_len = 0
            for end in range(idx + 1, n + 1):
                tok = tokens[end - 1]
                cur_len += len(tok) if end == idx + 1 else 1 + len(tok)
                if cur_len > 20:
                    break
                cand = tuple(tokens[idx:end])
                if cand in funcs:
                    continue
                res = backtrack(end, funcs + [cand], main + [names[fi]])
                if res is not None:
                    return res

        return None

    result = backtrack(0, [], [])
    assert result is not None, "Could not compress path into 3 functions <= 20 chars"
    main_str, func_strs = result
    while len(func_strs) < 3:
        func_strs.append("L")
    assert len(main_str) <= 20
    assert all(len(s) <= 20 for s in func_strs)
    return main_str, func_strs


def expand_routine(main_str: str, func_strs: list[str]) -> str:
    mapping = {"A": func_strs[0], "B": func_strs[1], "C": func_strs[2]}
    return ",".join(mapping[c] for c in main_str.split(","))


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]

    # Get camera view first
    comp1 = IntcodeComputer(program)
    grid_str = "".join(chr(c) for c in comp1.run())
    tokens = trace_path(grid_str)
    main_str, func_strs = compress_path(tokens)
    assert expand_routine(main_str, func_strs) == ",".join(tokens)

    # Wake up vacuum robot
    program2 = program.copy()
    program2[0] = 2
    comp2 = IntcodeComputer(program2)
    input_str = f"{main_str}\n{func_strs[0]}\n{func_strs[1]}\n{func_strs[2]}\nn\n"
    outputs = comp2.run([ord(c) for c in input_str])
    assert comp2.halted, "Intcode computer did not halt"
    return outputs[-1]


if __name__ == "__main__":
    example = """#######...#####
#.....#...#...#
#.....#...#...#
......#...#...#
......#...###.#
......#.....#.#
^########...#.#
......#.#...#.#
......#########
........#...#..
....#########..
....#...#......
....#...#......
....#...#......
....#####......
"""
    ex_tokens = trace_path(example)
    assert ",".join(ex_tokens) == "R,8,R,8,R,4,R,4,R,8,L,6,L,2,R,4,R,4,R,8,R,8,R,8,L,6,L,2"
    ex_main, ex_funcs = compress_path(ex_tokens)
    assert expand_routine(ex_main, ex_funcs) == ",".join(ex_tokens)
    print("Example:", ex_main, ex_funcs)

    data = get_data(day=17, year=2019)
    program = [int(x) for x in data.strip().split(",")]
    grid_str = "".join(chr(c) for c in IntcodeComputer(program).run())
    tokens = trace_path(grid_str)
    main_str, func_strs = compress_path(tokens)
    print("Full path:", ",".join(tokens))
    print("Main:", main_str)
    print("A:", func_strs[0])
    print("B:", func_strs[1])
    print("C:", func_strs[2])
    ans = solve(data)
    print("Part 2:", ans)
