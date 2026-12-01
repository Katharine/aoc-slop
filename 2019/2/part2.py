from aocd import get_data


def run_intcode(program: list[int], noun: int, verb: int) -> int:
    mem = program.copy()
    mem[1] = noun
    mem[2] = verb
    ip = 0
    while True:
        opcode = mem[ip]
        if opcode == 99:
            break
        elif opcode == 1:
            a, b, dest = mem[ip + 1], mem[ip + 2], mem[ip + 3]
            mem[dest] = mem[a] + mem[b]
        elif opcode == 2:
            a, b, dest = mem[ip + 1], mem[ip + 2], mem[ip + 3]
            mem[dest] = mem[a] * mem[b]
        else:
            raise ValueError(f"Unknown opcode {opcode} at position {ip}")
        ip += 4
    return mem[0]


def solve(data: str, target: int = 19690720) -> int:
    program = [int(x) for x in data.strip().split(",")]
    for noun in range(100):
        for verb in range(100):
            if run_intcode(program, noun, verb) == target:
                return 100 * noun + verb
    raise ValueError(f"No noun/verb pair in 0..99 produces {target}")


if __name__ == "__main__":
    data = get_data(day=2, year=2019)
    assert solve(data, target=3706713) == 1202
    print(solve(data))
