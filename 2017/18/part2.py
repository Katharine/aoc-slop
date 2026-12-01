from collections import defaultdict, deque

from aocd import get_data


class Program:
    def __init__(self, pid: int, instructions: list[list[str]], inbox: deque[int], outbox: deque[int]):
        self.pid = pid
        self.instructions = instructions
        self.inbox = inbox
        self.outbox = outbox
        self.regs: dict[str, int] = defaultdict(int)
        self.regs["p"] = pid
        self.pc = 0
        self.sent = 0
        self.terminated = False

    def val(self, x: str) -> int:
        if x.lstrip("-").isdigit():
            return int(x)
        return self.regs[x]

    def run_until_blocked(self) -> bool:
        progressed = False
        while 0 <= self.pc < len(self.instructions):
            inst = self.instructions[self.pc]
            op = inst[0]
            if op == "snd":
                self.outbox.append(self.val(inst[1]))
                self.sent += 1
            elif op == "set":
                self.regs[inst[1]] = self.val(inst[2])
            elif op == "add":
                self.regs[inst[1]] += self.val(inst[2])
            elif op == "mul":
                self.regs[inst[1]] *= self.val(inst[2])
            elif op == "mod":
                self.regs[inst[1]] %= self.val(inst[2])
            elif op == "rcv":
                if not self.inbox:
                    return progressed
                self.regs[inst[1]] = self.inbox.popleft()
            elif op == "jgz":
                if self.val(inst[1]) > 0:
                    self.pc += self.val(inst[2])
                    progressed = True
                    continue
            else:
                raise ValueError(f"Unknown instruction: {inst}")
            self.pc += 1
            progressed = True
        self.terminated = True
        return progressed


def solve(data: str) -> int:
    instructions = [line.split() for line in data.strip().splitlines()]
    q0: deque[int] = deque()
    q1: deque[int] = deque()
    p0 = Program(0, instructions, inbox=q0, outbox=q1)
    p1 = Program(1, instructions, inbox=q1, outbox=q0)

    while True:
        prog0 = p0.run_until_blocked()
        prog1 = p1.run_until_blocked()
        if not prog0 and not prog1:
            break

    return p1.sent


EXAMPLE = """\
snd 1
snd 2
snd p
rcv a
rcv b
rcv c
rcv d
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 3
    print(solve(get_data(day=18, year=2017)))
