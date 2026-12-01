from aocd import get_data

REGS = {"a", "b", "c", "d"}


def parse(text: str) -> list[list[str]]:
    return [line.split() for line in text.strip().splitlines() if line.strip()]


def run(program: list[list[str]], initial_a: int = 12) -> int:
    prog = [inst[:] for inst in program]
    regs = {"a": initial_a, "b": 0, "c": 0, "d": 0}

    def val(x: str) -> int:
        return regs[x] if x in REGS else int(x)

    ip = 0
    n = len(prog)
    while 0 <= ip < n:
        # Peephole optimization for multiplication loop:
        # cpy X R1; (inc R2; dec R1 | dec R1; inc R2); jnz R1 -2; dec R3; jnz R3 -5
        if ip + 5 < n:
            i0, i1, i2, i3, i4, i5 = prog[ip : ip + 6]
            if (
                i0[0] == "cpy"
                and i0[2] in REGS
                and i3 == ["jnz", i0[2], "-2"]
                and i4[0] == "dec"
                and i4[1] in REGS
                and i5 == ["jnz", i4[1], "-5"]
            ):
                r1 = i0[2]
                r3 = i4[1]
                r2 = None
                if i1[0] == "inc" and i1[1] in REGS and i2 == ["dec", r1]:
                    r2 = i1[1]
                elif i1 == ["dec", r1] and i2[0] == "inc" and i2[1] in REGS:
                    r2 = i2[1]
                if r2 is not None and len({r1, r2, r3}) == 3 and i0[1] not in {r1, r2, r3}:
                    vx = val(i0[1])
                    if vx > 0 and regs[r3] > 0:
                        regs[r2] += vx * regs[r3]
                        regs[r1] = 0
                        regs[r3] = 0
                        ip += 6
                        continue

        # Peephole optimization for addition loop:
        # (inc R2; dec R1 | dec R1; inc R2); jnz R1 -2
        if ip + 2 < n:
            i0, i1, i2 = prog[ip : ip + 3]
            if i2[0] == "jnz" and i2[1] in REGS and i2[2] == "-2":
                r1 = i2[1]
                r2 = None
                if i0[0] == "inc" and i0[1] in REGS and i1 == ["dec", r1]:
                    r2 = i0[1]
                elif i0 == ["dec", r1] and i1[0] == "inc" and i1[1] in REGS:
                    r2 = i1[1]
                if r2 is not None and r1 != r2 and regs[r1] > 0:
                    regs[r2] += regs[r1]
                    regs[r1] = 0
                    ip += 3
                    continue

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
    return run(parse(text), initial_a=12)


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
    data = get_data(day=23, year=2016)
    assert run(parse(data), initial_a=7) == 11026
    print(solve(data))
