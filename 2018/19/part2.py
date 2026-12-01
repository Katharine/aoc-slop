import math
from aocd import get_data
from part1 import parse_program


def sum_of_divisors(n: int) -> int:
    total = 0
    limit = math.isqrt(n)
    for d in range(1, limit + 1):
        if n % d == 0:
            total += d
            other = n // d
            if other != d:
                total += other
    return total


def extract_target(ip_reg: int, program: list[tuple[str, int, int, int]], initial_r0: int) -> int:
    """Run initialization until the main divisor-sum loop begins at ip == 1."""
    regs = [0, 0, 0, 0, 0, 0]
    regs[0] = initial_r0
    ip = 0
    n = len(program)

    while 0 <= ip < n:
        if ip == 1:
            # Find the target register from the loop's comparison instruction (eqrr _ target _)
            target_reg = next(b for op, a, b, c in program[1:16] if op == "eqrr")
            return regs[target_reg]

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

    raise RuntimeError("Program halted before reaching main loop at ip == 1")


def solve(text: str, initial_r0: int = 1) -> int:
    ip_reg, program = parse_program(text)
    target = extract_target(ip_reg, program, initial_r0=initial_r0)
    return sum_of_divisors(target)


if __name__ == "__main__":
    data = get_data(day=19, year=2018)
    # Cross-check against Part 1 (initial_r0 = 0)
    part1_check = solve(data, initial_r0=0)
    assert part1_check == 1344, f"Expected 1344 for r0=0, got {part1_check}"
    print(solve(data, initial_r0=1))
