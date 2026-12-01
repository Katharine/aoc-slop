from aocd import get_data


def parse_program(text: str):
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    ip_reg = int(lines[0].split()[1])
    program = []
    for line in lines[1:]:
        parts = line.split()
        program.append((parts[0], int(parts[1]), int(parts[2]), int(parts[3])))
    return ip_reg, program


def run(ip_reg: int, program: list[tuple[str, int, int, int]], initial_r0: int = 0) -> list[int]:
    regs = [0, 0, 0, 0, 0, 0]
    regs[0] = initial_r0
    ip = 0
    n = len(program)

    while 0 <= ip < n:
        regs[ip_reg] = ip
        op, a, b, c = program[ip]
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
            raise ValueError(f"Unknown opcode: {op}")

        ip = regs[ip_reg] + 1

    return regs


def solve(text: str) -> int:
    ip_reg, program = parse_program(text)
    regs = run(ip_reg, program, initial_r0=0)
    return regs[0]


EXAMPLE = """#ip 0
seti 5 0 1
seti 6 0 2
addi 0 1 0
addr 1 2 3
setr 1 0 0
seti 8 0 4
seti 9 0 5
"""


if __name__ == "__main__":
    ex_regs = run(*parse_program(EXAMPLE))
    assert ex_regs == [6, 5, 6, 0, 0, 9], f"Example failed: {ex_regs}"
    assert solve(EXAMPLE) == 6
    data = get_data(day=19, year=2018)
    print(solve(data))
