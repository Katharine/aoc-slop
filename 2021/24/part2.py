from aocd import get_data

from part1 import parse_blocks, run_alu, test_examples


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
                digits[j] = 1
                digits[i] = 1 + delta
            else:
                digits[i] = 1
                digits[j] = 1 - delta
        else:
            raise ValueError(f"Unexpected div_z: {div_z}")

    assert not stack
    assert all(1 <= d <= 9 for d in digits)
    assert run_alu(program, digits)["z"] == 0
    return "".join(str(d) for d in digits)


if __name__ == "__main__":
    test_examples()
    data = get_data(day=24, year=2021)
    print(solve(data))
