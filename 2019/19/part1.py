from collections import defaultdict
from aocd import get_data


def run_intcode(program, inputs):
    mem = defaultdict(int, enumerate(program))
    ip = 0
    rb = 0
    in_idx = 0
    outputs = []

    def get_param(offset, mode):
        val = mem[ip + offset]
        if mode == 0:
            return mem[val]
        elif mode == 1:
            return val
        elif mode == 2:
            return mem[rb + val]
        raise ValueError(f"Unknown read mode: {mode}")

    def get_addr(offset, mode):
        val = mem[ip + offset]
        if mode == 0:
            return val
        elif mode == 2:
            return rb + val
        raise ValueError(f"Unknown write mode: {mode}")

    while True:
        instr = mem[ip]
        op = instr % 100
        m1 = (instr // 100) % 10
        m2 = (instr // 1000) % 10
        m3 = (instr // 10000) % 10

        if op == 99:
            break
        elif op == 1:
            mem[get_addr(3, m3)] = get_param(1, m1) + get_param(2, m2)
            ip += 4
        elif op == 2:
            mem[get_addr(3, m3)] = get_param(1, m1) * get_param(2, m2)
            ip += 4
        elif op == 3:
            mem[get_addr(1, m1)] = inputs[in_idx]
            in_idx += 1
            ip += 2
        elif op == 4:
            outputs.append(get_param(1, m1))
            ip += 2
        elif op == 5:
            if get_param(1, m1) != 0:
                ip = get_param(2, m2)
            else:
                ip += 3
        elif op == 6:
            if get_param(1, m1) == 0:
                ip = get_param(2, m2)
            else:
                ip += 3
        elif op == 7:
            mem[get_addr(3, m3)] = 1 if get_param(1, m1) < get_param(2, m2) else 0
            ip += 4
        elif op == 8:
            mem[get_addr(3, m3)] = 1 if get_param(1, m1) == get_param(2, m2) else 0
            ip += 4
        elif op == 9:
            rb += get_param(1, m1)
            ip += 2
        else:
            raise ValueError(f"Unknown opcode {op} at ip={ip}")

    return outputs


def solve(data):
    program = [int(x) for x in data.strip().split(",")]
    count = 0
    grid = []
    for y in range(50):
        row = []
        for x in range(50):
            out = run_intcode(program, [x, y])
            assert len(out) == 1 and out[0] in (0, 1)
            count += out[0]
            row.append("#" if out[0] else ".")
        grid.append("".join(row))
    return count, grid


if __name__ == "__main__":
    data = get_data(day=19, year=2019)
    ans, grid = solve(data)
    for row in grid:
        print(row)
    print("Answer:", ans)
