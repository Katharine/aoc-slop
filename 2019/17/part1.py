from collections import defaultdict
from aocd import get_data


class IntcodeComputer:
    def __init__(self, program):
        self.mem = defaultdict(int, enumerate(program))
        self.ip = 0
        self.rb = 0
        self.halted = False

    def _read(self, offset, mode):
        val = self.mem[self.ip + offset]
        if mode == 0:
            return self.mem[val]
        elif mode == 1:
            return val
        elif mode == 2:
            return self.mem[self.rb + val]
        raise ValueError(f"Unknown read mode: {mode}")

    def _write(self, offset, mode, value):
        addr = self.mem[self.ip + offset]
        if mode == 0:
            self.mem[addr] = value
        elif mode == 2:
            self.mem[self.rb + addr] = value
        else:
            raise ValueError(f"Unknown write mode: {mode}")

    def run(self, inputs=()):
        in_iter = iter(inputs)
        outputs = []
        while not self.halted:
            instr = self.mem[self.ip]
            op = instr % 100
            m1 = (instr // 100) % 10
            m2 = (instr // 1000) % 10
            m3 = (instr // 10000) % 10

            if op == 1:
                self._write(3, m3, self._read(1, m1) + self._read(2, m2))
                self.ip += 4
            elif op == 2:
                self._write(3, m3, self._read(1, m1) * self._read(2, m2))
                self.ip += 4
            elif op == 3:
                try:
                    val = next(in_iter)
                except StopIteration:
                    return outputs
                self._write(1, m1, val)
                self.ip += 2
            elif op == 4:
                outputs.append(self._read(1, m1))
                self.ip += 2
            elif op == 5:
                if self._read(1, m1) != 0:
                    self.ip = self._read(2, m2)
                else:
                    self.ip += 3
            elif op == 6:
                if self._read(1, m1) == 0:
                    self.ip = self._read(2, m2)
                else:
                    self.ip += 3
            elif op == 7:
                self._write(3, m3, 1 if self._read(1, m1) < self._read(2, m2) else 0)
                self.ip += 4
            elif op == 8:
                self._write(3, m3, 1 if self._read(1, m1) == self._read(2, m2) else 0)
                self.ip += 4
            elif op == 9:
                self.rb += self._read(1, m1)
                self.ip += 2
            elif op == 99:
                self.halted = True
            else:
                raise ValueError(f"Unknown opcode {op} at ip={self.ip}")
        return outputs


def alignment_sum(grid_str: str) -> int:
    lines = [line for line in grid_str.splitlines() if line]
    h = len(lines)
    w = len(lines[0])
    scaffolds = set("#^v<>")
    total = 0
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if (
                lines[y][x] in scaffolds
                and lines[y - 1][x] in scaffolds
                and lines[y + 1][x] in scaffolds
                and lines[y][x - 1] in scaffolds
                and lines[y][x + 1] in scaffolds
            ):
                total += x * y
    return total


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    comp = IntcodeComputer(program)
    outputs = comp.run()
    grid_str = "".join(chr(c) for c in outputs)
    return alignment_sum(grid_str)


if __name__ == "__main__":
    example = """..#..........
..#..........
#######...###
#.#...#...#.#
#############
..#...#...#..
..#####...^..
"""
    assert alignment_sum(example) == 76, alignment_sum(example)

    data = get_data(day=17, year=2019)
    program = [int(x) for x in data.strip().split(",")]
    comp = IntcodeComputer(program)
    grid_str = "".join(chr(c) for c in comp.run())
    print(grid_str)
    print("Part 1:", alignment_sum(grid_str))
