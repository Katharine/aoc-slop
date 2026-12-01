from collections import deque
from itertools import permutations
from aocd import get_data


def run_intcode(program: list[int], inputs: list[int]) -> list[int]:
    mem = list(program)
    ip = 0
    in_q = deque(inputs)
    outputs = []

    def get_param(offset: int, modes: int) -> int:
        mode = (modes // (10 ** (offset - 1))) % 10
        val = mem[ip + offset]
        if mode == 0:
            return mem[val]
        elif mode == 1:
            return val
        else:
            raise ValueError(f"Unknown mode: {mode}")

    while True:
        instr = mem[ip]
        opcode = instr % 100
        modes = instr // 100

        if opcode == 99:
            break
        elif opcode == 1:
            a = get_param(1, modes)
            b = get_param(2, modes)
            mem[mem[ip + 3]] = a + b
            ip += 4
        elif opcode == 2:
            a = get_param(1, modes)
            b = get_param(2, modes)
            mem[mem[ip + 3]] = a * b
            ip += 4
        elif opcode == 3:
            mem[mem[ip + 1]] = in_q.popleft()
            ip += 2
        elif opcode == 4:
            outputs.append(get_param(1, modes))
            ip += 2
        elif opcode == 5:
            a = get_param(1, modes)
            b = get_param(2, modes)
            ip = b if a != 0 else ip + 3
        elif opcode == 6:
            a = get_param(1, modes)
            b = get_param(2, modes)
            ip = b if a == 0 else ip + 3
        elif opcode == 7:
            a = get_param(1, modes)
            b = get_param(2, modes)
            mem[mem[ip + 3]] = 1 if a < b else 0
            ip += 4
        elif opcode == 8:
            a = get_param(1, modes)
            b = get_param(2, modes)
            mem[mem[ip + 3]] = 1 if a == b else 0
            ip += 4
        else:
            raise ValueError(f"Unknown opcode {opcode} at ip={ip}")

    return outputs


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    best = None
    for phases in permutations(range(5)):
        signal = 0
        for phase in phases:
            out = run_intcode(program, [phase, signal])
            assert len(out) == 1
            signal = out[0]
        if best is None or signal > best:
            best = signal
    assert best is not None
    return best


def test_examples() -> None:
    ex1 = "3,15,3,16,1002,16,10,16,1,16,15,15,4,15,99,0,0"
    assert solve(ex1) == 43210

    ex2 = "3,23,3,24,1002,24,10,24,1002,23,-1,23,101,5,23,23,1,24,23,23,4,23,99,0,0"
    assert solve(ex2) == 54321

    ex3 = (
        "3,31,3,32,1002,32,10,32,1001,31,-2,31,1007,31,0,33,"
        "1002,33,7,33,1,33,31,31,1,32,31,31,4,31,99,0,0,0"
    )
    assert solve(ex3) == 65210


if __name__ == "__main__":
    test_examples()
    data = get_data(day=7, year=2019)
    print(solve(data))
