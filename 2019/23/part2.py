from collections import defaultdict, deque
from aocd import get_data


class IntcodeVM:
    def __init__(self, program: list[int], initial_inputs: list[int] | None = None):
        self.mem: dict[int, int] = defaultdict(int, enumerate(program))
        self.ip = 0
        self.rb = 0
        self.halted = False
        self.in_queue: deque[int] = deque(initial_inputs or [])
        self.out_buf: list[int] = []

    def _get(self, offset: int, mode: int) -> int:
        val = self.mem[self.ip + offset]
        if mode == 0:
            return self.mem[val]
        if mode == 1:
            return val
        if mode == 2:
            return self.mem[self.rb + val]
        raise ValueError(f"Unknown read mode: {mode}")

    def _addr(self, offset: int, mode: int) -> int:
        val = self.mem[self.ip + offset]
        if mode == 0:
            return val
        if mode == 2:
            return self.rb + val
        raise ValueError(f"Unknown write mode: {mode}")

    def run_until_io(self):
        """Run until one input is consumed, a 3-value packet is emitted, or halt."""
        mem = self.mem
        while not self.halted:
            instr = mem[self.ip]
            op = instr % 100
            m1 = (instr // 100) % 10
            m2 = (instr // 1000) % 10
            m3 = (instr // 10000) % 10

            if op == 1:
                mem[self._addr(3, m3)] = self._get(1, m1) + self._get(2, m2)
                self.ip += 4
            elif op == 2:
                mem[self._addr(3, m3)] = self._get(1, m1) * self._get(2, m2)
                self.ip += 4
            elif op == 3:
                if self.in_queue:
                    val = self.in_queue.popleft()
                    empty = False
                else:
                    val = -1
                    empty = True
                mem[self._addr(1, m1)] = val
                self.ip += 2
                return ("input", empty)
            elif op == 4:
                self.out_buf.append(self._get(1, m1))
                self.ip += 2
                if len(self.out_buf) == 3:
                    dest, x, y = self.out_buf
                    self.out_buf.clear()
                    return ("packet", (dest, x, y))
            elif op == 5:
                if self._get(1, m1) != 0:
                    self.ip = self._get(2, m2)
                else:
                    self.ip += 3
            elif op == 6:
                if self._get(1, m1) == 0:
                    self.ip = self._get(2, m2)
                else:
                    self.ip += 3
            elif op == 7:
                mem[self._addr(3, m3)] = 1 if self._get(1, m1) < self._get(2, m2) else 0
                self.ip += 4
            elif op == 8:
                mem[self._addr(3, m3)] = 1 if self._get(1, m1) == self._get(2, m2) else 0
                self.ip += 4
            elif op == 9:
                self.rb += self._get(1, m1)
                self.ip += 2
            elif op == 99:
                self.halted = True
                return ("halt", None)
            else:
                raise ValueError(f"Unknown opcode {op} at ip={self.ip}")
        return ("halt", None)


def solve(data: str, idle_threshold: int = 2) -> int:
    program = [int(x) for x in data.strip().split(",")]
    vms = [IntcodeVM(program, [addr]) for addr in range(50)]

    nat_packet: tuple[int, int] | None = None
    last_nat_y: int | None = None
    idle_rounds = 0

    while True:
        all_idle = True
        for vm in vms:
            event, payload = vm.run_until_io()
            if event == "packet":
                all_idle = False
                dest, x, y = payload
                if dest == 255:
                    nat_packet = (x, y)
                else:
                    vms[dest].in_queue.append(x)
                    vms[dest].in_queue.append(y)
            elif event == "input":
                empty = payload
                if not empty:
                    all_idle = False

        if all_idle and all(not vm.in_queue for vm in vms):
            idle_rounds += 1
        else:
            idle_rounds = 0

        if idle_rounds >= idle_threshold and nat_packet is not None:
            x, y = nat_packet
            if y == last_nat_y:
                return y
            last_nat_y = y
            vms[0].in_queue.append(x)
            vms[0].in_queue.append(y)
            idle_rounds = 0


if __name__ == "__main__":
    data = get_data(day=23, year=2019)
    print(solve(data))
