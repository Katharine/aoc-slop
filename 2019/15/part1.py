from collections import defaultdict, deque
from aocd import get_data


class IntcodeVM:
    def __init__(self, program: list[int]):
        self.mem: dict[int, int] = defaultdict(int)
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

    def step_io(self, inp: int) -> int:
        inp_consumed = False
        while not self.halted:
            instr = self.mem[self.ip]
            op = instr % 100
            m1 = (instr // 100) % 10
            m2 = (instr // 1000) % 10
            m3 = (instr // 10000) % 10

            if op == 1:
                self.mem[self._addr(3, m3)] = self._get(1, m1) + self._get(2, m2)
                self.ip += 4
            elif op == 2:
                self.mem[self._addr(3, m3)] = self._get(1, m1) * self._get(2, m2)
                self.ip += 4
            elif op == 3:
                if inp_consumed:
                    raise RuntimeError("VM requested more than one input")
                self.mem[self._addr(1, m1)] = inp
                inp_consumed = True
                self.ip += 2
            elif op == 4:
                out = self._get(1, m1)
                self.ip += 2
                return out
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
                self.mem[self._addr(3, m3)] = 1 if self._get(1, m1) < self._get(2, m2) else 0
                self.ip += 4
            elif op == 8:
                self.mem[self._addr(3, m3)] = 1 if self._get(1, m1) == self._get(2, m2) else 0
                self.ip += 4
            elif op == 9:
                self.rb += self._get(1, m1)
                self.ip += 2
            elif op == 99:
                self.halted = True
                raise RuntimeError("VM halted unexpectedly")
            else:
                raise ValueError(f"Unknown opcode {op} at ip={self.ip}")
        raise RuntimeError("VM halted")


DIRS = {
    1: (0, -1),  # north
    2: (0, 1),   # south
    3: (-1, 0),  # west
    4: (1, 0),   # east
}
OPPOSITE = {1: 2, 2: 1, 3: 4, 4: 3}


def explore(move_fn):
    grid: dict[tuple[int, int], int] = {(0, 0): 1}
    oxygen_pos = None

    def dfs(x: int, y: int):
        nonlocal oxygen_pos
        for cmd, (dx, dy) in DIRS.items():
            nx, ny = x + dx, y + dy
            if (nx, ny) in grid:
                continue
            status = move_fn(cmd)
            grid[(nx, ny)] = status
            if status != 0:
                if status == 2:
                    oxygen_pos = (nx, ny)
                dfs(nx, ny)
                back_status = move_fn(OPPOSITE[cmd])
                assert back_status in (1, 2), f"Backtrack failed: {back_status}"

    dfs(0, 0)
    return grid, oxygen_pos


def shortest_path(grid: dict[tuple[int, int], int], start: tuple[int, int], target: tuple[int, int]) -> list[int]:
    q = deque([(start, [])])
    seen = {start}
    while q:
        (x, y), path = q.popleft()
        if (x, y) == target:
            return path
        for cmd, (dx, dy) in DIRS.items():
            nxt = (x + dx, y + dy)
            if nxt not in seen and grid.get(nxt, 0) != 0:
                seen.add(nxt)
                q.append((nxt, path + [cmd]))
    raise RuntimeError("No path found")


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    vm = IntcodeVM(program)
    grid, oxygen_pos = explore(vm.step_io)
    assert oxygen_pos is not None, "Oxygen system not found"
    path = shortest_path(grid, (0, 0), oxygen_pos)

    # Verify path by replaying on a fresh VM
    verify_vm = IntcodeVM(program)
    for i, cmd in enumerate(path):
        status = verify_vm.step_io(cmd)
        if i < len(path) - 1:
            assert status == 1, f"Unexpected status {status} at step {i}"
        else:
            assert status == 2, f"Expected status 2 at final step, got {status}"

    return len(path)


def _test_example():
    # Example from problem description:
    #    ##
    #   #..#
    #   O.#
    #    #
    # Droid starts at (1, 1) which is '.' to the left of the right '.'
    # Wait: north=(1,0) is #, east=(2,1) is ., west=(0,1) is #, south=(1,2) is .,
    # south from (1,2) is (1,3)=#, west from (1,2) is (0,2)=O.
    example_grid = {
        (1, 0): 0, (2, 0): 0,
        (0, 1): 0, (1, 1): 1, (2, 1): 1, (3, 1): 0,
        (0, 2): 2, (1, 2): 1, (2, 2): 0,
        (1, 3): 0,
    }
    pos = [1, 1]

    def mock_move(cmd: int) -> int:
        dx, dy = DIRS[cmd]
        nx, ny = pos[0] + dx, pos[1] + dy
        st = example_grid.get((nx, ny), 0)
        if st != 0:
            pos[0], pos[1] = nx, ny
        return st

    grid, oxy = explore(mock_move)
    assert oxy == (-1, 1)
    path = shortest_path(grid, (0, 0), oxy)
    assert len(path) == 2, f"Expected 2, got {len(path)}"


if __name__ == "__main__":
    _test_example()
    data = get_data(day=15, year=2019)
    print(solve(data))
