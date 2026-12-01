from aocd import get_data

REGS = {"a", "b", "c", "d"}


def parse(text: str) -> list[list[str]]:
    return [line.split() for line in text.strip().splitlines() if line.strip()]


def run(program: list[list[str]], initial_a: int = 7) -> int:
    prog = [inst[:] for inst in program]
    regs = {"a": initial_a, "b": 0, "c": 0, "d": 0}

    def val(x: str) -> int:
        return regs[x] if x in REGS else int(x)

    ip = 0
    n = len(prog)
    while 0 <= ip < n:
        inst = prog[ip]
        op = inst[0]

        if op == "cpy":
            x, y = inst[1], inst[2]
            if y in REGS:
                regs[y] = val(x)
            ip += 1
        elif op == "inc":
            x = inst[1]
            if x in REGS:
                regs[x] += 1
            ip += 1
        elif op == "dec":
            x = inst[1]
            if x in REGS:
                regs[x] -= 1
            ip += 1
        elif op == "jnz":
            x, y = inst[1], inst[2]
            if val(x) != 0:
                ip += val(y)
            else:
                ip += 1
        elif op == "tgl":
            target = ip + val(inst[1])
            if 0 <= target < n:
                tinst = prog[target]
                if len(tinst) == 2:
                    tinst[0] = "dec" if tinst[0] == "inc" else "inc"
                elif len(tinst) == 3:
                    tinst[0] = "cpy" if tinst[0] == "jnz" else "jnz"
            ip += 1
        else:
            ip += 1

    return regs["a"]


def solve(text: str) -> int:
    return run(parse(text), initial_a=7)


if __name__ == "__main__":
    example = """
cpy 2 a
tgl a
tgl a
tgl a
cpy 1 a
dec a
dec a
"""
    assert run(parse(example), initial_a=0) == 3
    print(solve(get_data(day=23, year=2016)))
