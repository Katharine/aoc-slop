from aocd import get_data


def run_intcode(program: list[int]) -> list[int]:
    mem = program.copy()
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
    return mem


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    program[1] = 12
    program[2] = 2
    return run_intcode(program)[0]


def test_examples() -> None:
    assert run_intcode([1, 9, 10, 3, 2, 3, 11, 0, 99, 30, 40, 50]) == [
        3500, 9, 10, 70, 2, 3, 11, 0, 99, 30, 40, 50
    ]
    assert run_intcode([1, 0, 0, 0, 99]) == [2, 0, 0, 0, 99]
    assert run_intcode([2, 3, 0, 3, 99]) == [2, 3, 0, 6, 99]
    assert run_intcode([2, 4, 4, 5, 99, 0]) == [2, 4, 4, 5, 99, 9801]
    assert run_intcode([1, 1, 1, 4, 99, 5, 6, 0, 99]) == [
        30, 1, 1, 4, 2, 5, 6, 0, 99
    ]


if __name__ == "__main__":
    test_examples()
    data = get_data(day=2, year=2019)
    print(solve(data))
