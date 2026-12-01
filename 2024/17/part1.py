import re
from aocd import get_data


def parse(text: str) -> tuple[int, int, int, list[int]]:
    nums = list(map(int, re.findall(r"-?\d+", text)))
    return nums[0], nums[1], nums[2], nums[3:]


def run_program(a: int, b: int, c: int, program: list[int]) -> tuple[list[int], int, int, int]:
    ip = 0
    out: list[int] = []
    n = len(program)

    def combo(op: int) -> int:
        if op <= 3:
            return op
        if op == 4:
            return a
        if op == 5:
            return b
        if op == 6:
            return c
        raise ValueError(f"Reserved combo operand: {op}")

    while ip < n:
        opcode = program[ip]
        operand = program[ip + 1]
        if opcode == 0:  # adv
            a = a >> combo(operand)
        elif opcode == 1:  # bxl
            b = b ^ operand
        elif opcode == 2:  # bst
            b = combo(operand) & 7
        elif opcode == 3:  # jnz
            if a != 0:
                ip = operand
                continue
        elif opcode == 4:  # bxc
            b = b ^ c
        elif opcode == 5:  # out
            out.append(combo(operand) & 7)
        elif opcode == 6:  # bdv
            b = a >> combo(operand)
        elif opcode == 7:  # cdv
            c = a >> combo(operand)
        else:
            raise ValueError(f"Unknown opcode: {opcode}")
        ip += 2

    return out, a, b, c


def solve(text: str) -> str:
    a, b, c, program = parse(text)
    out, _, _, _ = run_program(a, b, c, program)
    return ",".join(map(str, out))


def _test() -> None:
    # Example 1: C=9, program 2,6 -> B=1
    _, _, b, _ = run_program(0, 0, 9, [2, 6])
    assert b == 1

    # Example 2: A=10, program 5,0,5,1,5,4 -> output 0,1,2
    out, _, _, _ = run_program(10, 0, 0, [5, 0, 5, 1, 5, 4])
    assert out == [0, 1, 2]

    # Example 3: A=2024, program 0,1,5,4,3,0 -> output 4,2,5,6,7,7,7,7,3,1,0, A=0
    out, a, _, _ = run_program(2024, 0, 0, [0, 1, 5, 4, 3, 0])
    assert out == [4, 2, 5, 6, 7, 7, 7, 7, 3, 1, 0] and a == 0

    # Example 4: B=29, program 1,7 -> B=26
    _, _, b, _ = run_program(0, 29, 0, [1, 7])
    assert b == 26

    # Example 5: B=2024, C=43690, program 4,0 -> B=44354
    _, _, b, _ = run_program(0, 2024, 43690, [4, 0])
    assert b == 44354

    # Full example
    sample = """Register A: 729
Register B: 0
Register C: 0

Program: 0,1,5,4,3,0"""
    assert solve(sample) == "4,6,3,5,6,3,5,2,1,0"


if __name__ == "__main__":
    _test()
    data = get_data(day=17, year=2024)
    print(solve(data))
