from collections import defaultdict
from aocd import get_data


def run_intcode(program, inputs):
    mem = defaultdict(int, enumerate(program))
    ip = 0
    rb = 0
    in_idx = 0
    outputs = []

    while True:
        instr = mem[ip]
        op = instr % 100
        if op == 99:
            break

        m1 = (instr // 100) % 10
        m2 = (instr // 1000) % 10
        m3 = (instr // 10000) % 10

        if op == 1:
            p1 = mem[ip + 1]
            v1 = mem[p1] if m1 == 0 else (p1 if m1 == 1 else mem[rb + p1])
            p2 = mem[ip + 2]
            v2 = mem[p2] if m2 == 0 else (p2 if m2 == 1 else mem[rb + p2])
            p3 = mem[ip + 3]
            mem[p3 if m3 == 0 else rb + p3] = v1 + v2
            ip += 4
        elif op == 2:
            p1 = mem[ip + 1]
            v1 = mem[p1] if m1 == 0 else (p1 if m1 == 1 else mem[rb + p1])
            p2 = mem[ip + 2]
            v2 = mem[p2] if m2 == 0 else (p2 if m2 == 1 else mem[rb + p2])
            p3 = mem[ip + 3]
            mem[p3 if m3 == 0 else rb + p3] = v1 * v2
            ip += 4
        elif op == 3:
            p1 = mem[ip + 1]
            mem[p1 if m1 == 0 else rb + p1] = inputs[in_idx]
            in_idx += 1
            ip += 2
        elif op == 4:
            p1 = mem[ip + 1]
            v1 = mem[p1] if m1 == 0 else (p1 if m1 == 1 else mem[rb + p1])
            outputs.append(v1)
            ip += 2
        elif op == 5:
            p1 = mem[ip + 1]
            v1 = mem[p1] if m1 == 0 else (p1 if m1 == 1 else mem[rb + p1])
            if v1 != 0:
                p2 = mem[ip + 2]
                ip = mem[p2] if m2 == 0 else (p2 if m2 == 1 else mem[rb + p2])
            else:
                ip += 3
        elif op == 6:
            p1 = mem[ip + 1]
            v1 = mem[p1] if m1 == 0 else (p1 if m1 == 1 else mem[rb + p1])
            if v1 == 0:
                p2 = mem[ip + 2]
                ip = mem[p2] if m2 == 0 else (p2 if m2 == 1 else mem[rb + p2])
            else:
                ip += 3
        elif op == 7:
            p1 = mem[ip + 1]
            v1 = mem[p1] if m1 == 0 else (p1 if m1 == 1 else mem[rb + p1])
            p2 = mem[ip + 2]
            v2 = mem[p2] if m2 == 0 else (p2 if m2 == 1 else mem[rb + p2])
            p3 = mem[ip + 3]
            mem[p3 if m3 == 0 else rb + p3] = 1 if v1 < v2 else 0
            ip += 4
        elif op == 8:
            p1 = mem[ip + 1]
            v1 = mem[p1] if m1 == 0 else (p1 if m1 == 1 else mem[rb + p1])
            p2 = mem[ip + 2]
            v2 = mem[p2] if m2 == 0 else (p2 if m2 == 1 else mem[rb + p2])
            p3 = mem[ip + 3]
            mem[p3 if m3 == 0 else rb + p3] = 1 if v1 == v2 else 0
            ip += 4
        elif op == 9:
            p1 = mem[ip + 1]
            v1 = mem[p1] if m1 == 0 else (p1 if m1 == 1 else mem[rb + p1])
            rb += v1
            ip += 2
        else:
            raise ValueError(f"Unknown opcode {op} at ip={ip}")

    return outputs


def find_square(in_beam, size=100, start_y=10):
    x = 0
    y = max(start_y, size - 1)
    # Find initial x on row y
    while not in_beam(x, y):
        x += 1

    while True:
        while not in_beam(x, y):
            x += 1
        y_top = y - (size - 1)
        if in_beam(x + size - 1, y_top):
            return x, y_top
        y += 1


def solve(data, size=100):
    program = [int(x) for x in data.strip().split(",")]
    cache = {}

    def in_beam(x, y):
        if x < 0 or y < 0:
            return False
        key = (x, y)
        if key not in cache:
            cache[key] = run_intcode(program, [x, y])[0] == 1
        return cache[key]

    x, y = find_square(in_beam, size=size, start_y=size - 1)
    # Verify all 4 corners and edges of the found square
    for i in range(size):
        assert in_beam(x + i, y), f"Top edge failed at ({x+i}, {y})"
        assert in_beam(x + i, y + size - 1), f"Bottom edge failed at ({x+i}, {y+size-1})"
        assert in_beam(x, y + i), f"Left edge failed at ({x}, {y+i})"
        assert in_beam(x + size - 1, y + i), f"Right edge failed at ({x+size-1}, {y+i})"
    # Verify shifting left or up fails
    assert not (in_beam(x - 1, y + size - 1) and in_beam(x - 1 + size - 1, y))
    assert not (in_beam(x, y - 1 + size - 1) and in_beam(x + size - 1, y - 1))

    return x * 10000 + y, (x, y), len(cache)


def test_example():
    example = """\
#.......................................
.#......................................
..##....................................
...###..................................
....###.................................
.....####...............................
......#####.............................
......######............................
.......#######..........................
........########........................
.........#########......................
..........#########.....................
...........##########...................
...........############.................
............############................
.............#############..............
..............##############............
...............###############..........
................###############.........
................#################.......
.................########OOOOOOOOOO.....
..................#######OOOOOOOOOO#....
...................######OOOOOOOOOO###..
....................#####OOOOOOOOOO#####
.....................####OOOOOOOOOO#####
.....................####OOOOOOOOOO#####
......................###OOOOOOOOOO#####
.......................##OOOOOOOOOO#####
........................#OOOOOOOOOO#####
.........................OOOOOOOOOO#####
..........................##############
..........................##############
...........................#############
............................############
.............................###########""".splitlines()

    def in_beam(x, y):
        if 0 <= y < len(example) and 0 <= x < len(example[y]):
            return example[y][x] in ("#", "O")
        return False

    x, y = find_square(in_beam, size=10, start_y=9)
    assert (x, y) == (25, 20), f"Expected (25, 20), got {(x, y)}"
    assert x * 10000 + y == 250020


if __name__ == "__main__":
    test_example()
    print("Example passed!")
    data = get_data(day=19, year=2019)
    ans, (x, y), queries = solve(data, size=100)
    print(f"Top-left: ({x}, {y}), queries: {queries}")
    print("Answer:", ans)
