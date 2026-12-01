from aocd import get_data


def parse(text: str) -> tuple[int, int]:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    p1 = int(lines[0].split(": ")[1])
    p2 = int(lines[1].split(": ")[1])
    return p1, p2


def solve(text: str) -> int:
    pos = list(parse(text))
    scores = [0, 0]
    die = 1
    rolls = 0
    turn = 0

    while True:
        move = 0
        for _ in range(3):
            move += die
            die = die % 100 + 1
        rolls += 3

        pos[turn] = (pos[turn] - 1 + move) % 10 + 1
        scores[turn] += pos[turn]

        if scores[turn] >= 1000:
            return scores[1 - turn] * rolls

        turn = 1 - turn


if __name__ == "__main__":
    example = """Player 1 starting position: 4
Player 2 starting position: 8"""
    assert solve(example) == 739785, f"Expected 739785, got {solve(example)}"

    data = get_data(day=21, year=2021)
    print(solve(data))
