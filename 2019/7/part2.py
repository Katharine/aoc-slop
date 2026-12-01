from collections import deque
from itertools import permutations
from aocd import get_data


class IntcodeVM:
    def __init__(self, program: list[int], inputs: list[int] | None = None) -> None:
        self.mem = list(program)
        self.ip = 0
        self.inputs = deque(inputs or [])
        self.outputs: deque[int] = deque()
        self.halted = False

    def _get_param(self, offset: int, modes: int) -> int:
        mode = (modes // (10 ** (offset - 1))) % 10
        val = self.mem[self.ip + offset]
        if mode == 0:
            return self.mem[val]
        elif mode == 1:
            return val
        else:
            raise ValueError(f"Unknown mode: {mode}")

    def run(self) -> None:
        while not self.halted:
            instr = self.mem[self.ip]
            opcode = instr % 100
            modes = instr // 100

            if opcode == 99:
                self.halted = True
                break
            elif opcode == 1:
                a = self._get_param(1, modes)
                b = self._get_param(2, modes)
                self.mem[self.mem[self.ip + 3]] = a + b
                self.ip += 4
            elif opcode == 2:
                a = self._get_param(1, modes)
                b = self._get_param(2, modes)
                self.mem[self.mem[self.ip + 3]] = a * b
                self.ip += 4
            elif opcode == 3:
                if not self.inputs:
                    return
                self.mem[self.mem[self.ip + 1]] = self.inputs.popleft()
                self.ip += 2
            elif opcode == 4:
                self.outputs.append(self._get_param(1, modes))
                self.ip += 2
            elif opcode == 5:
                a = self._get_param(1, modes)
                b = self._get_param(2, modes)
                self.ip = b if a != 0 else self.ip + 3
            elif opcode == 6:
                a = self._get_param(1, modes)
                b = self._get_param(2, modes)
                self.ip = b if a == 0 else self.ip + 3
            elif opcode == 7:
                a = self._get_param(1, modes)
                b = self._get_param(2, modes)
                self.mem[self.mem[self.ip + 3]] = 1 if a < b else 0
                self.ip += 4
            elif opcode == 8:
                a = self._get_param(1, modes)
                b = self._get_param(2, modes)
                self.mem[self.mem[self.ip + 3]] = 1 if a == b else 0
                self.ip += 4
            else:
                raise ValueError(f"Unknown opcode {opcode} at ip={self.ip}")


def run_feedback_loop(program: list[int], phases: tuple[int, ...]) -> int:
    amps = [IntcodeVM(program, [phase]) for phase in phases]
    amps[0].inputs.append(0)
    last_e_output = None

    while not all(amp.halted for amp in amps):
        progressed = False
        for i, amp in enumerate(amps):
            if amp.halted:
                continue
            prev_ip = amp.ip
            amp.run()
            if amp.ip != prev_ip or amp.halted:
                progressed = True
            next_amp = amps[(i + 1) % len(amps)]
            while amp.outputs:
                val = amp.outputs.popleft()
                next_amp.inputs.append(val)
                if i == len(amps) - 1:
                    last_e_output = val
                progressed = True
        if not progressed:
            raise RuntimeError("Deadlock detected in amplifier feedback loop")

    assert last_e_output is not None
    return last_e_output


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    best = None
    for phases in permutations(range(5, 10)):
        signal = run_feedback_loop(program, phases)
        if best is None or signal > best:
            best = signal
    assert best is not None
    return best


def test_examples() -> None:
    ex1 = (
        "3,26,1001,26,-4,26,3,27,1002,27,2,27,1,27,26,"
        "27,4,27,1001,28,-1,28,1005,28,6,99,0,0,5"
    )
    assert solve(ex1) == 139629729

    ex2 = (
        "3,52,1001,52,-5,52,3,53,1,52,56,54,1007,54,5,55,1005,55,26,1001,54,"
        "-5,54,1105,1,12,1,53,54,53,1008,54,0,55,1001,55,1,55,2,53,55,53,4,"
        "53,1001,56,-1,56,1005,56,6,99,0,0,0,0,10"
    )
    assert solve(ex2) == 18216


if __name__ == "__main__":
    test_examples()
    data = get_data(day=7, year=2019)
    print(solve(data))
