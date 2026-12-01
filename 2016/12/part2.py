from aocd import get_data


def parse_program(text: str) -> list[tuple[str, ...]]:
    return [tuple(line.split()) for line in text.strip().splitlines() if line.strip()]


def run_program(program: list[tuple[str, ...]], init_regs: dict[str, int] | None = None) -> dict[str, int]:
    regs = {"a": 0, "b": 0, "c": 0, "d": 0}
    if init_regs:
        regs.update(init_regs)

    def val(x: str) -> int:
        return regs[x] if x in regs else int(x)

    n = len(program)
    ip = 0
    while 0 <= ip < n:
        # Peephole optimization for simple add loops:
        # inc X; dec Y; jnz Y -2  (or dec Y; inc X; jnz Y -2)
        if ip + 2 < n:
            i0, i1, i2 = program[ip], program[ip + 1], program[ip + 2]
            if i2[0] == "jnz" and i2[2] == "-2":
                if i0[0] == "inc" and i1[0] == "dec" and i1[1] == i2[1] and i0[1] != i1[1] and regs[i1[1]] > 0:
                    regs[i0[1]] += regs[i1[1]]
                    regs[i1[1]] = 0
                    ip += 3
                    continue
                if i0[0] == "dec" and i1[0] == "inc" and i0[1] == i2[1] and i0[1] != i1[1] and regs[i0[1]] > 0:
                    regs[i1[1]] += regs[i0[1]]
                    regs[i0[1]] = 0
                    ip += 3
                    continue

        inst = program[ip]
        op = inst[0]
        if op == "cpy":
            regs[inst[2]] = val(inst[1])
            ip += 1
        elif op == "inc":
            regs[inst[1]] += 1
            ip += 1
        elif op == "dec":
            regs[inst[1]] -= 1
            ip += 1
        elif op == "jnz":
            if val(inst[1]) != 0:
                ip += val(inst[2])
            else:
                ip += 1
        else:
            raise ValueError(f"Unknown instruction: {inst}")
    return regs


def solve(text: str) -> int:
    program = parse_program(text)
    return run_program(program, init_regs={"c": 1})["a"]


if __name__ == "__main__":
    example = """
cpy 41 a
inc a
inc a
dec a
jnz a 2
dec a
"""
    assert solve(example) == 42, f"Example failed: {solve(example)}"

    data = get_data(day=12, year=2016)
    print(solve(data))
