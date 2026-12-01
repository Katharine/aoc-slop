from aocd import get_data


def run_alu(program: str, inputs: list[int]) -> dict[str, int]:
    regs = {"w": 0, "x": 0, "y": 0, "z": 0}
    it = iter(inputs)

    def val(tok: str) -> int:
        return regs[tok] if tok in regs else int(tok)

    for line in program.strip().splitlines():
        parts = line.split()
        op = parts[0]
        a = parts[1]
        if op == "inp":
            regs[a] = next(it)
        elif op == "add":
            regs[a] += val(parts[2])
        elif op == "mul":
            regs[a] *= val(parts[2])
        elif op == "div":
            b = val(parts[2])
            if b == 0:
                raise ZeroDivisionError("ALU div by zero")
            # Truncate toward zero
            regs[a] = int(regs[a] / b)
        elif op == "mod":
            b = val(parts[2])
            if regs[a] < 0 or b <= 0:
                raise ValueError("Invalid ALU mod")
            regs[a] %= b
        elif op == "eql":
            regs[a] = 1 if regs[a] == val(parts[2]) else 0
        else:
            raise ValueError(f"Unknown op: {op}")
    return regs


def parse_blocks(program: str) -> list[tuple[int, int, int]]:
    lines = program.strip().splitlines()
    assert len(lines) == 14 * 18
    blocks = []
    for i in range(14):
        chunk = lines[i * 18 : (i + 1) * 18]
        assert chunk[0] == "inp w"
        assert chunk[1] == "mul x 0"
        assert chunk[2] == "add x z"
        assert chunk[3] == "mod x 26"
        assert chunk[4].startswith("div z ")
        assert chunk[5].startswith("add x ")
        assert chunk[6] == "eql x w"
        assert chunk[7] == "eql x 0"
        assert chunk[8] == "mul y 0"
        assert chunk[9] == "add y 25"
        assert chunk[10] == "mul y x"
        assert chunk[11] == "add y 1"
        assert chunk[12] == "mul z y"
        assert chunk[13] == "mul y 0"
        assert chunk[14] == "add y w"
        assert chunk[15].startswith("add y ")
        assert chunk[16] == "mul y x"
        assert chunk[17] == "add z y"

        div_z = int(chunk[4].split()[2])
        add_x = int(chunk[5].split()[2])
        add_y = int(chunk[15].split()[2])
        blocks.append((div_z, add_x, add_y))
    return blocks


def solve(program: str) -> str:
    blocks = parse_blocks(program)
    stack: list[tuple[int, int]] = []
    digits = [0] * 14

    for i, (div_z, add_x, add_y) in enumerate(blocks):
        if div_z == 1:
            assert add_x >= 10
            stack.append((i, add_y))
        elif div_z == 26:
            j, prev_y = stack.pop()
            delta = prev_y + add_x
            # digits[i] = digits[j] + delta
            if delta >= 0:
                digits[i] = 9
                digits[j] = 9 - delta
            else:
                digits[j] = 9
                digits[i] = 9 + delta
        else:
            raise ValueError(f"Unexpected div_z: {div_z}")

    assert not stack
    assert all(1 <= d <= 9 for d in digits)
    assert run_alu(program, digits)["z"] == 0
    return "".join(str(d) for d in digits)


def test_examples() -> None:
    ex1 = "inp x\nmul x -1"
    assert run_alu(ex1, [5])["x"] == -5
    assert run_alu(ex1, [-3])["x"] == 3

    ex2 = "inp z\ninp x\nmul z 3\neql z x"
    assert run_alu(ex2, [4, 12])["z"] == 1
    assert run_alu(ex2, [4, 11])["z"] == 0

    ex3 = "\n".join([
        "inp w",
        "add z w",
        "mod z 2",
        "div w 2",
        "add y w",
        "mod y 2",
        "div w 2",
        "add x w",
        "mod x 2",
        "div w 2",
        "mod w 2",
    ])
    for n in range(16):
        regs = run_alu(ex3, [n])
        assert (regs["w"], regs["x"], regs["y"], regs["z"]) == (
            (n >> 3) & 1,
            (n >> 2) & 1,
            (n >> 1) & 1,
            n & 1,
        )


if __name__ == "__main__":
    test_examples()
    data = get_data(day=24, year=2021)
    print(solve(data))
