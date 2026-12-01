from aocd import get_data
from part1 import IntcodeComputer


def process_outputs(
    outputs: list[int],
    screen: dict[tuple[int, int], int],
    score: int,
    ball_x: int,
    paddle_x: int,
) -> tuple[int, int, int]:
    assert len(outputs) % 3 == 0
    for i in range(0, len(outputs), 3):
        x, y, val = outputs[i], outputs[i + 1], outputs[i + 2]
        if x == -1 and y == 0:
            score = val
        else:
            screen[(x, y)] = val
            if val == 3:
                paddle_x = x
            elif val == 4:
                ball_x = x
    return score, ball_x, paddle_x


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    program[0] = 2
    comp = IntcodeComputer(program)

    screen: dict[tuple[int, int], int] = {}
    score = 0
    ball_x = 0
    paddle_x = 0
    pending: list[int] = []

    while not comp.halted:
        outputs = comp.run(pending)
        score, ball_x, paddle_x = process_outputs(
            outputs, screen, score, ball_x, paddle_x
        )
        if ball_x < paddle_x:
            pending = [-1]
        elif ball_x > paddle_x:
            pending = [1]
        else:
            pending = [0]

    remaining_blocks = sum(1 for v in screen.values() if v == 2)
    assert remaining_blocks == 0, f"Game ended with {remaining_blocks} blocks left"
    return score


if __name__ == "__main__":
    # Example test from problem description
    ex_screen: dict[tuple[int, int], int] = {}
    ex_score, ex_bx, ex_px = process_outputs(
        [1, 2, 3, 6, 5, 4, -1, 0, 12345], ex_screen, 0, 0, 0
    )
    assert ex_score == 12345
    assert ex_px == 1
    assert ex_bx == 6

    data = get_data(day=13, year=2019)
    print(solve(data))
