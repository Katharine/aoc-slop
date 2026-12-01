from aocd import get_data


def parse(data: str) -> list[tuple[str, int]]:
    instructions = []
    for line in data.strip().splitlines():
        op, arg = line.split()
        instructions.append((op, int(arg)))
    return instructions


def run(instructions: list[tuple[str, int]]) -> tuple[bool, int]:
    acc = 0
    pc = 0
    visited: set[int] = set()
    n = len(instructions)
    while pc not in visited and 0 <= pc < n:
        visited.add(pc)
        op, arg = instructions[pc]
        if op == "acc":
            acc += arg
            pc += 1
        elif op == "jmp":
            pc += arg
        elif op == "nop":
            pc += 1
        else:
            raise ValueError(f"Unknown op: {op}")
    return pc == n, acc


def solve(data: str) -> int:
    instructions = parse(data)
    for i, (op, arg) in enumerate(instructions):
        if op == "acc":
            continue
        swapped = "nop" if op == "jmp" else "jmp"
        instructions[i] = (swapped, arg)
        terminated, acc = run(instructions)
        instructions[i] = (op, arg)
        if terminated:
            return acc
    raise RuntimeError("No single swap caused termination")


if __name__ == "__main__":
    example = """nop +0
acc +1
jmp +4
acc +3
jmp -3
acc -99
acc +1
jmp -4
acc +6"""
    assert solve(example) == 8, f"Expected 8, got {solve(example)}"
    data = get_data(day=8, year=2020)
    print(solve(data))
