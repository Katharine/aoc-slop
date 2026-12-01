from aocd import get_data


def is_composite(n: int) -> bool:
    if n < 4:
        return False
    if n % 2 == 0:
        return True
    d = 3
    while d * d <= n:
        if n % d == 0:
            return True
        d += 2
    return False


def solve(data: str) -> int:
    instructions = [line.split() for line in data.strip().splitlines() if line.strip()]
    regs = {c: 0 for c in "abcdefgh"}
    regs["a"] = 1

    def val(x: str) -> int:
        return regs[x] if x in regs else int(x)

    # Execute initialization prefix until entering the main loop (set f 1 at ip == 8)
    ip = 0
    while 0 <= ip < 8:
        op, x, y = instructions[ip]
        if op == "set":
            regs[x] = val(y)
        elif op == "sub":
            regs[x] -= val(y)
        elif op == "mul":
            regs[x] *= val(y)
        elif op == "jnz":
            if val(x) != 0:
                ip += val(y)
                continue
        ip += 1

    b_start = regs["b"]
    c_end = regs["c"]

    # Extract loop increment from `sub b -<step>` (instruction 30)
    assert instructions[30][0] == "sub" and instructions[30][1] == "b"
    step = -int(instructions[30][2])

    return sum(1 for b in range(b_start, c_end + 1, step) if is_composite(b))


if __name__ == "__main__":
    data = get_data(day=23, year=2017)
    print(solve(data))
