from aocd import get_data


def solve(data: str) -> int:
    instructions = [line.split() for line in data.strip().splitlines() if line.strip()]
    regs = {c: 0 for c in "abcdefgh"}

    def val(x: str) -> int:
        return regs[x] if x in regs else int(x)

    ip = 0
    mul_count = 0
    while 0 <= ip < len(instructions):
        op, x, y = instructions[ip]
        if op == "set":
            regs[x] = val(y)
        elif op == "sub":
            regs[x] -= val(y)
        elif op == "mul":
            regs[x] *= val(y)
            mul_count += 1
        elif op == "jnz":
            if val(x) != 0:
                ip += val(y)
                continue
        else:
            raise ValueError(f"Unknown op: {op}")
        ip += 1

    return mul_count


if __name__ == "__main__":
    data = get_data(day=23, year=2017)
    print(solve(data))
