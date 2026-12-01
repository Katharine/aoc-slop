from aocd import get_data


def parse(data: str):
    lines = data.strip().splitlines()
    ip_reg = int(lines[0].split()[1])
    program = []
    for line in lines[1:]:
        parts = line.split()
        program.append((parts[0], int(parts[1]), int(parts[2]), int(parts[3])))
    return ip_reg, program


def exec_op(op: str, a: int, b: int, c: int, regs: list[int]) -> None:
    if op == "addr":
        regs[c] = regs[a] + regs[b]
    elif op == "addi":
        regs[c] = regs[a] + b
    elif op == "mulr":
        regs[c] = regs[a] * regs[b]
    elif op == "muli":
        regs[c] = regs[a] * b
    elif op == "banr":
        regs[c] = regs[a] & regs[b]
    elif op == "bani":
        regs[c] = regs[a] & b
    elif op == "borr":
        regs[c] = regs[a] | regs[b]
    elif op == "bori":
        regs[c] = regs[a] | b
    elif op == "setr":
        regs[c] = regs[a]
    elif op == "seti":
        regs[c] = a
    elif op == "gtir":
        regs[c] = 1 if a > regs[b] else 0
    elif op == "gtri":
        regs[c] = 1 if regs[a] > b else 0
    elif op == "gtrr":
        regs[c] = 1 if regs[a] > regs[b] else 0
    elif op == "eqir":
        regs[c] = 1 if a == regs[b] else 0
    elif op == "eqri":
        regs[c] = 1 if regs[a] == b else 0
    elif op == "eqrr":
        regs[c] = 1 if regs[a] == regs[b] else 0
    else:
        raise ValueError(f"Unknown op: {op}")


def solve(data: str) -> int:
    ip_reg, program = parse(data)
    # Find the comparison against register 0
    check_ip = None
    target_reg = None
    for idx, (op, a, b, c) in enumerate(program):
        if op == "eqrr" and (a == 0 or b == 0):
            check_ip = idx
            target_reg = b if a == 0 else a
            break
    assert check_ip is not None and target_reg is not None

    regs = [0] * 6
    ip = 0
    while 0 <= ip < len(program):
        if ip == check_ip:
            return regs[target_reg]
        regs[ip_reg] = ip
        op, a, b, c = program[ip]
        exec_op(op, a, b, c, regs)
        ip = regs[ip_reg] + 1
    raise RuntimeError("Program halted before reaching check_ip")


if __name__ == "__main__":
    data = get_data(day=21, year=2018)
    ans = solve(data)
    print(ans)
