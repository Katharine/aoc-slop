from aocd import get_data


def parse(data: str) -> list[list[str]]:
    return [line.split() for line in data.strip().splitlines()]


def produces_clock_signal(program: list[list[str]], init_a: int) -> bool:
    regs = {"a": init_a, "b": 0, "c": 0, "d": 0}

    def val(x: str) -> int:
        return regs[x] if x in regs else int(x)

    ip = 0
    n = len(program)
    expected = 0
    seen_out_states: set[tuple[int, int, int, int, int, int]] = set()

    while 0 <= ip < n:
        inst = program[ip]
        op = inst[0]
        if op == "cpy":
            if inst[2] in regs:
                regs[inst[2]] = val(inst[1])
            ip += 1
        elif op == "inc":
            if inst[1] in regs:
                regs[inst[1]] += 1
            ip += 1
        elif op == "dec":
            if inst[1] in regs:
                regs[inst[1]] -= 1
            ip += 1
        elif op == "jnz":
            if val(inst[1]) != 0:
                ip += val(inst[2])
            else:
                ip += 1
        elif op == "out":
            v = val(inst[1])
            if v != expected:
                return False
            state = (ip, regs["a"], regs["b"], regs["c"], regs["d"], expected)
            if state in seen_out_states:
                return True
            seen_out_states.add(state)
            expected = 1 - expected
            ip += 1
        else:
            raise ValueError(f"Unknown instruction: {inst}")
    return False


def solve(data: str) -> int:
    program = parse(data)
    a = 1
    while True:
        if produces_clock_signal(program, a):
            return a
        a += 1


if __name__ == "__main__":
    data = get_data(day=25, year=2016)
    print(solve(data))
