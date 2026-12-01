from aocd import get_data


def parse(data: str) -> list[tuple[str, ...]]:
    program = []
    for line in data.strip().splitlines():
        parts = line.replace(",", "").split()
        op = parts[0]
        if op == "jmp":
            program.append((op, int(parts[1])))
        elif op in ("jie", "jio"):
            program.append((op, parts[1], int(parts[2])))
        else:
            program.append((op, parts[1]))
    return program


def run(program: list[tuple[str, ...]], a: int = 0, b: int = 0) -> dict[str, int]:
    regs = {"a": a, "b": b}
    ip = 0
    while 0 <= ip < len(program):
        inst = program[ip]
        op = inst[0]
        if op == "hlf":
            regs[inst[1]] //= 2
            ip += 1
        elif op == "tpl":
            regs[inst[1]] *= 3
            ip += 1
        elif op == "inc":
            regs[inst[1]] += 1
            ip += 1
        elif op == "jmp":
            ip += inst[1]
        elif op == "jie":
            ip += inst[2] if regs[inst[1]] % 2 == 0 else 1
        elif op == "jio":
            ip += inst[2] if regs[inst[1]] == 1 else 1
        else:
            raise ValueError(f"Unknown instruction: {inst}")
    return regs


def solve(data: str) -> int:
    return run(parse(data), a=1)["b"]


if __name__ == "__main__":
    example = """\
inc a
jio a, +2
tpl a
inc a
"""
    assert run(parse(example), a=1)["a"] == 7

    data = get_data(day=23, year=2015)
    print(solve(data))
