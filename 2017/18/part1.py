from collections import defaultdict

from aocd import get_data


def solve(data: str) -> int:
    instructions = [line.split() for line in data.strip().splitlines()]
    regs: dict[str, int] = defaultdict(int)

    def val(x: str) -> int:
        if x.lstrip("-").isdigit():
            return int(x)
        return regs[x]

    pc = 0
    last_sound = None
    while 0 <= pc < len(instructions):
        inst = instructions[pc]
        op = inst[0]
        if op == "snd":
            last_sound = val(inst[1])
        elif op == "set":
            regs[inst[1]] = val(inst[2])
        elif op == "add":
            regs[inst[1]] += val(inst[2])
        elif op == "mul":
            regs[inst[1]] *= val(inst[2])
        elif op == "mod":
            regs[inst[1]] %= val(inst[2])
        elif op == "rcv":
            if val(inst[1]) != 0:
                assert last_sound is not None
                return last_sound
        elif op == "jgz":
            if val(inst[1]) > 0:
                pc += val(inst[2])
                continue
        else:
            raise ValueError(f"Unknown instruction: {inst}")
        pc += 1
    raise RuntimeError("Program terminated without recovering a frequency")


EXAMPLE = """\
set a 1
add a 2
mul a a
mod a 5
snd a
set a 0
rcv a
jgz a -1
set a 1
jgz a -2
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 4
    print(solve(get_data(day=18, year=2017)))
