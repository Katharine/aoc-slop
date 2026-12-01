from aocd import get_data


def parse(data: str):
    lines = data.strip().splitlines()
    ip_reg = int(lines[0].split()[1])
    program = []
    for line in lines[1:]:
        parts = line.split()
        program.append((parts[0], int(parts[1]), int(parts[2]), int(parts[3])))
    return ip_reg, program


def solve(data: str) -> int:
    _, program = parse(data)
    assert program[6][0] == "bori"
    assert program[7][0] == "seti"
    assert program[8][0] == "bani"
    assert program[10][0] == "bani"
    assert program[11][0] == "muli"
    assert program[13][0] == "gtir"

    or_const = program[6][2]
    init_const = program[7][1]
    byte_mask = program[8][2]
    mask = program[10][2]
    mul_const = program[11][2]
    div_const = program[13][1]

    seen: set[int] = set()
    last = 0
    r5 = 0
    while True:
        r1 = r5 | or_const
        r5 = init_const
        while True:
            r5 = (((r5 + (r1 & byte_mask)) & mask) * mul_const) & mask
            if r1 < div_const:
                break
            r1 //= div_const
        if r5 in seen:
            return last
        seen.add(r5)
        last = r5


if __name__ == "__main__":
    data = get_data(day=21, year=2018)
    print(solve(data))
