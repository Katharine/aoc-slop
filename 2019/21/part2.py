from collections import defaultdict
from aocd import get_data


def run_intcode(program: list[int], inputs: list[int]) -> list[int]:
    mem = defaultdict(int, enumerate(program))
    ip = 0
    rb = 0
    in_idx = 0
    outputs: list[int] = []

    def get_param(offset: int, mode: int) -> int:
        val = mem[ip + offset]
        if mode == 0:
            return mem[val]
        if mode == 1:
            return val
        if mode == 2:
            return mem[rb + val]
        raise ValueError(f"Unknown read mode {mode}")

    def get_addr(offset: int, mode: int) -> int:
        val = mem[ip + offset]
        if mode == 0:
            return val
        if mode == 2:
            return rb + val
        raise ValueError(f"Unknown write mode {mode}")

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


def run_springscript(program: list[int], script: str) -> tuple[str, int | None]:
    inputs = [ord(ch) for ch in script]
    outputs = run_intcode(program, inputs)
    text_chars = []
    damage = None
    for val in outputs:
        if 0 <= val < 128:
            text_chars.append(chr(val))
        else:
            damage = val
    return "".join(text_chars), damage


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    # Jump if any of A, B, C is a hole, D is ground, and from D we can either step (E) or jump (H):
    # (!A | !B | !C) & D & (E | H)
    script = "\n".join([
        "NOT A J",
        "NOT B T",
        "OR T J",
        "NOT C T",
        "OR T J",
        "AND D J",
        "NOT E T",
        "NOT T T",
        "OR H T",
        "AND T J",
        "RUN",
        "",
    ])
    text, damage = run_springscript(program, script)
    if damage is None:
        raise RuntimeError(f"Springdroid failed:\n{text}")
    return damage


if __name__ == "__main__":
    data = get_data(day=21, year=2019)
    print(solve(data))
