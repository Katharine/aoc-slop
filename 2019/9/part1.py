from collections import defaultdict
from aocd import get_data


def run_intcode(program: list[int], inputs: list[int] | None = None) -> list[int]:
    mem: defaultdict[int, int] = defaultdict(int)
    for i, v in enumerate(program):
        mem[i] = v

    ip = 0
    rb = 0
    inp_iter = iter(inputs or [])
    outputs: list[int] = []

    def get_addr(offset: int, mode: int) -> int:
        if mode == 0:
            addr = mem[ip + offset]
        elif mode == 2:
            addr = rb + mem[ip + offset]
        else:
            raise ValueError(f"Invalid write/address mode {mode} at ip={ip}")
        if addr < 0:
            raise ValueError(f"Negative memory address {addr} at ip={ip}")
        return addr

    def read(offset: int, mode: int) -> int:
        if mode == 1:
            return mem[ip + offset]
        return mem[get_addr(offset, mode)]

    while True:
        instr = mem[ip]
        op = instr % 100
        m1 = (instr // 100) % 10
        m2 = (instr // 1000) % 10
        m3 = (instr // 10000) % 10

        if op == 99:
            break
        elif op == 1:
            mem[get_addr(3, m3)] = read(1, m1) + read(2, m2)
            ip += 4
        elif op == 2:
            mem[get_addr(3, m3)] = read(1, m1) * read(2, m2)
            ip += 4
        elif op == 3:
            mem[get_addr(1, m1)] = next(inp_iter)
            ip += 2
        elif op == 4:
            outputs.append(read(1, m1))
            ip += 2
        elif op == 5:
            ip = read(2, m2) if read(1, m1) != 0 else ip + 3
        elif op == 6:
            ip = read(2, m2) if read(1, m1) == 0 else ip + 3
        elif op == 7:
            mem[get_addr(3, m3)] = 1 if read(1, m1) < read(2, m2) else 0
            ip += 4
        elif op == 8:
            mem[get_addr(3, m3)] = 1 if read(1, m1) == read(2, m2) else 0
            ip += 4
        elif op == 9:
            rb += read(1, m1)
            ip += 2
        else:
            raise ValueError(f"Unknown opcode {op} (instr={instr}) at ip={ip}")

    return outputs


def parse(data: str) -> list[int]:
    return [int(x) for x in data.strip().split(",")]


def solve(data: str) -> int:
    outputs = run_intcode(parse(data), [1])
    assert len(outputs) == 1, f"Expected 1 output, got {outputs}"
    return outputs[0]


if __name__ == "__main__":
    # Verify examples from puzzle description
    ex1 = [109, 1, 204, -1, 1001, 100, 1, 100, 1008, 100, 16, 101, 1006, 101, 0, 99]
    assert run_intcode(ex1) == ex1

    ex2 = [1102, 34915192, 34915192, 7, 4, 7, 99, 0]
    out2 = run_intcode(ex2)
    assert len(out2) == 1 and len(str(out2[0])) == 16

    ex3 = [104, 1125899906842624, 99]
    assert run_intcode(ex3) == [1125899906842624]

    data = get_data(day=9, year=2019)
    print(solve(data))
