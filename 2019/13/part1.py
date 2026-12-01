from collections import defaultdict
from aocd import get_data


class IntcodeComputer:
    def __init__(self, program: list[int]):
        self.mem = defaultdict(int)
        for i, v in enumerate(program):
            self.mem[i] = v
        self.ip = 0
        self.rb = 0
        self.halted = False

    def _get(self, offset: int, mode: int) -> int:
        val = self.mem[self.ip + offset]
        if mode == 0:
            return self.mem[val]
        elif mode == 1:
            return val
        elif mode == 2:
            return self.mem[self.rb + val]
        raise ValueError(f"Unknown read mode {mode}")

    def _addr(self, offset: int, mode: int) -> int:
        val = self.mem[self.ip + offset]
        if mode == 0:
            return val
        elif mode == 2:
            return self.rb + val
        raise ValueError(f"Unknown write mode {mode}")

    def run(self, inputs=None):
        in_iter = iter(inputs) if inputs is not None else iter(())
        outputs = []
        while not self.halted:
            instr = self.mem[self.ip]
            op = instr % 100
            m1 = (instr // 100) % 10
            m2 = (instr // 1000) % 10
            m3 = (instr // 10000) % 10

            if op == 1:
                a = self._get(1, m1)
                b = self._get(2, m2)
                self.mem[self._addr(3, m3)] = a + b
                self.ip += 4
            elif op == 2:
                a = self._get(1, m1)
                b = self._get(2, m2)
                self.mem[self._addr(3, m3)] = a * b
                self.ip += 4
            elif op == 3:
                try:
                    val = next(in_iter)
                except StopIteration:
                    return outputs
                self.mem[self._addr(1, m1)] = val
                self.ip += 2
            elif op == 4:
                outputs.append(self._get(1, m1))
                self.ip += 2
            elif op == 5:
                a = self._get(1, m1)
                b = self._get(2, m2)
                self.ip = b if a != 0 else self.ip + 3
            elif op == 6:
                a = self._get(1, m1)
                b = self._get(2, m2)
                self.ip = b if a == 0 else self.ip + 3
            elif op == 7:
                a = self._get(1, m1)
                b = self._get(2, m2)
                self.mem[self._addr(3, m3)] = 1 if a < b else 0
                self.ip += 4
            elif op == 8:
                a = self._get(1, m1)
                b = self._get(2, m2)
                self.mem[self._addr(3, m3)] = 1 if a == b else 0
                self.ip += 4
            elif op == 9:
                self.rb += self._get(1, m1)
                self.ip += 2
            elif op == 99:
                self.halted = True
            else:
                raise ValueError(f"Unknown opcode {op} at ip={self.ip}")
        return outputs


def parse_screen(outputs: list[int]) -> dict[tuple[int, int], int]:
    assert len(outputs) % 3 == 0
    screen = {}
    for i in range(0, len(outputs), 3):
        x, y, tile_id = outputs[i], outputs[i + 1], outputs[i + 2]
        screen[(x, y)] = tile_id
    return screen


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    comp = IntcodeComputer(program)
    outputs = comp.run()
    assert comp.halted, "Program did not halt"
    screen = parse_screen(outputs)
    return sum(1 for v in screen.values() if v == 2)


if __name__ == "__main__":
    # Example test from problem description
    ex_screen = parse_screen([1, 2, 3, 6, 5, 4])
    assert ex_screen == {(1, 2): 3, (6, 5): 4}

    data = get_data(day=13, year=2019)
    print(solve(data))
