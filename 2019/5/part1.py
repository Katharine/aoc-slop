from aocd import get_data


def run_intcode(program: list[int], inputs: list[int]) -> tuple[list[int], list[int]]:
    mem = list(program)
    ip = 0
    in_idx = 0
    outputs: list[int] = []

    def get_param(offset: int, mode: int) -> int:
        val = mem[ip + offset]
        if mode == 0:
            return mem[val]
        if mode == 1:
            return val
        raise ValueError(f"Unknown parameter mode: {mode}")

    while True:
        instr = mem[ip]
        opcode = instr % 100
        mode1 = (instr // 100) % 10
        mode2 = (instr // 1000) % 10

        if opcode == 99:
            break
        elif opcode == 1:
            a = get_param(1, mode1)
            b = get_param(2, mode2)
            dest = mem[ip + 3]
            mem[dest] = a + b
            ip += 4
        elif opcode == 2:
            a = get_param(1, mode1)
            b = get_param(2, mode2)
            dest = mem[ip + 3]
            mem[dest] = a * b
            ip += 4
        elif opcode == 3:
            dest = mem[ip + 1]
            mem[dest] = inputs[in_idx]
            in_idx += 1
            ip += 2
        elif opcode == 4:
            outputs.append(get_param(1, mode1))
            ip += 2
        else:
            raise ValueError(f"Unknown opcode {opcode} at ip={ip} (instr={instr})")

    return outputs, mem


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    outputs, _ = run_intcode(program, [1])
    assert all(x == 0 for x in outputs[:-1]), f"Diagnostic failures: {outputs}"
    return outputs[-1]


def _test() -> None:
    out, _ = run_intcode([3, 0, 4, 0, 99], [42])
    assert out == [42]

    _, mem = run_intcode([1002, 4, 3, 4, 33], [])
    assert mem[4] == 99

    _, mem = run_intcode([1101, 100, -1, 4, 0], [])
    assert mem[4] == 99


if __name__ == "__main__":
    _test()
    data = get_data(day=5, year=2019)
    print(solve(data))
