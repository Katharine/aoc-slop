from collections import defaultdict
from aocd import get_data


class IntcodeComputer:
    def __init__(self, program: list[int]):
        self.mem = defaultdict(int, enumerate(program))
        self.ip = 0
        self.rb = 0
        self.halted = False

    def _get_param(self, offset: int, mode: int) -> int:
        val = self.mem[self.ip + offset]
        if mode == 0:
            return self.mem[val]
        if mode == 1:
            return val
        if mode == 2:
            return self.mem[self.rb + val]
        raise ValueError(f"Unknown read mode: {mode}")

    def _get_addr(self, offset: int, mode: int) -> int:
        val = self.mem[self.ip + offset]
        if mode == 0:
            return val
        if mode == 2:
            return self.rb + val
        raise ValueError(f"Unknown write mode: {mode}")

    def run(self, get_input):
        """Generator that yields outputs until halted."""
        while not self.halted:
            instr = self.mem[self.ip]
            op = instr % 100
            m1 = (instr // 100) % 10
            m2 = (instr // 1000) % 10
            m3 = (instr // 10000) % 10

            if op == 99:
                self.halted = True
                return
            elif op == 1:
                a = self._get_param(1, m1)
                b = self._get_param(2, m2)
                self.mem[self._get_addr(3, m3)] = a + b
                self.ip += 4
            elif op == 2:
                a = self._get_param(1, m1)
                b = self._get_param(2, m2)
                self.mem[self._get_addr(3, m3)] = a * b
                self.ip += 4
            elif op == 3:
                self.mem[self._get_addr(1, m1)] = get_input()
                self.ip += 2
            elif op == 4:
                out = self._get_param(1, m1)
                self.ip += 2
                yield out
            elif op == 5:
                a = self._get_param(1, m1)
                b = self._get_param(2, m2)
                self.ip = b if a != 0 else self.ip + 3
            elif op == 6:
                a = self._get_param(1, m1)
                b = self._get_param(2, m2)
                self.ip = b if a == 0 else self.ip + 3
            elif op == 7:
                a = self._get_param(1, m1)
                b = self._get_param(2, m2)
                self.mem[self._get_addr(3, m3)] = 1 if a < b else 0
                self.ip += 4
            elif op == 8:
                a = self._get_param(1, m1)
                b = self._get_param(2, m2)
                self.mem[self._get_addr(3, m3)] = 1 if a == b else 0
                self.ip += 4
            elif op == 9:
                self.rb += self._get_param(1, m1)
                self.ip += 2
            else:
                raise ValueError(f"Unknown opcode {op} at ip={self.ip}")


DIRS = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # UP, RIGHT, DOWN, LEFT


def run_robot(program: list[int], start_color: int = 0) -> dict[tuple[int, int], int]:
    panels: dict[tuple[int, int], int] = {}
    if start_color != 0:
        panels[(0, 0)] = start_color
    x, y = 0, 0
    d = 0  # UP

    comp = IntcodeComputer(program)
    gen = comp.run(lambda: panels.get((x, y), 0))

    for color in gen:
        turn = next(gen)
        panels[(x, y)] = color
        if turn == 0:
            d = (d - 1) % 4
        elif turn == 1:
            d = (d + 1) % 4
        else:
            raise ValueError(f"Unknown turn: {turn}")
        dx, dy = DIRS[d]
        x += dx
        y += dy

    return panels


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    panels = run_robot(program, start_color=0)
    return len(panels)


def _test():
    # Test Intcode Day 9 features (quine & 16-digit number)
    quine = [109, 1, 204, -1, 1001, 100, 1, 100, 1008, 100, 16, 101, 1006, 101, 0, 99]
    assert list(IntcodeComputer(quine).run(lambda: 0)) == quine
    big = [1102, 34915192, 34915192, 7, 4, 7, 99, 0]
    assert len(str(list(IntcodeComputer(big).run(lambda: 0))[0])) == 16

    # Test robot movement example with synthetic outputs
    outputs = [1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0]
    # Build tiny Intcode program that outputs those values (reading input before each pair)
    prog = []
    for i in range(0, len(outputs), 2):
        prog.extend([3, 100, 104, outputs[i], 104, outputs[i + 1]])
    prog.append(99)
    panels = run_robot(prog, start_color=0)
    assert len(panels) == 6, f"Expected 6, got {len(panels)}"
    white = {pos for pos, c in panels.items() if c == 1}
    assert white == {(-1, 1), (0, 1), (1, 0), (1, -1)}, f"Unexpected white panels: {white}"


if __name__ == "__main__":
    _test()
    data = get_data(day=11, year=2019)
    print(solve(data))
