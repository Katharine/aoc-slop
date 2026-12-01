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
        elif opcode == 5:
            a = get_param(1, mode1)
            b = get_param(2, mode2)
            ip = b if a != 0 else ip + 3
        elif opcode == 6:
            a = get_param(1, mode1)
            b = get_param(2, mode2)
            ip = b if a == 0 else ip + 3
        elif opcode == 7:
            a = get_param(1, mode1)
            b = get_param(2, mode2)
            dest = mem[ip + 3]
            mem[dest] = 1 if a < b else 0
            ip += 4
        elif opcode == 8:
            a = get_param(1, mode1)
            b = get_param(2, mode2)
            dest = mem[ip + 3]
            mem[dest] = 1 if a == b else 0
            ip += 4
        else:
            raise ValueError(f"Unknown opcode {opcode} at ip={ip} (instr={instr})")

    return outputs, mem


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    outputs, _ = run_intcode(program, [5])
    assert len(outputs) == 1, f"Expected single output, got: {outputs}"
    return outputs[0]


def _test() -> None:
    eq_pos = [3, 9, 8, 9, 10, 9, 4, 9, 99, -1, 8]
    assert run_intcode(eq_pos, [8])[0] == [1]
    assert run_intcode(eq_pos, [7])[0] == [0]

    lt_pos = [3, 9, 7, 9, 10, 9, 4, 9, 99, -1, 8]
    assert run_intcode(lt_pos, [7])[0] == [1]
    assert run_intcode(lt_pos, [8])[0] == [0]

    eq_imm = [3, 3, 1108, -1, 8, 3, 4, 3, 99]
    assert run_intcode(eq_imm, [8])[0] == [1]
    assert run_intcode(eq_imm, [9])[0] == [0]

    lt_imm = [3, 3, 1107, -1, 8, 3, 4, 3, 99]
    assert run_intcode(lt_imm, [7])[0] == [1]
    assert run_intcode(lt_imm, [8])[0] == [0]

    jmp_pos = [3, 12, 6, 12, 15, 1, 13, 14, 13, 4, 13, 99, -1, 0, 1, 9]
    assert run_intcode(jmp_pos, [0])[0] == [0]
    assert run_intcode(jmp_pos, [5])[0] == [1]

    jmp_imm = [3, 3, 1105, -1, 9, 1101, 0, 0, 12, 4, 12, 99, 1]
    assert run_intcode(jmp_imm, [0])[0] == [0]
    assert run_intcode(jmp_imm, [-3])[0] == [1]

    larger = [
        3, 21, 1008, 21, 8, 20, 1005, 20, 22, 107, 8, 21, 20, 1006, 20, 31,
        1106, 0, 36, 98, 0, 0, 1002, 21, 125, 20, 4, 20, 1105, 1, 46, 104,
        999, 1105, 1, 46, 1101, 1000, 1, 20, 4, 20, 1105, 1, 46, 98, 99,
    ]
    assert run_intcode(larger, [7])[0] == [999]
    assert run_intcode(larger, [8])[0] == [1000]
    assert run_intcode(larger, [9])[0] == [1001]


if __name__ == "__main__":
    _test()
    data = get_data(day=5, year=2019)
    print(solve(data))
