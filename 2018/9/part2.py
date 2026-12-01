import re
from collections import deque
from aocd import get_data


def solve(num_players: int, last_marble: int) -> int:
    scores = [0] * num_players
    circle = deque([0])

    for marble in range(1, last_marble + 1):
        if marble % 23 == 0:
            circle.rotate(7)
            scores[(marble - 1) % num_players] += marble + circle.pop()
            circle.rotate(-1)
        else:
            circle.rotate(-1)
            circle.append(marble)

    return max(scores)


def parse_input(data: str) -> tuple[int, int]:
    nums = [int(x) for x in re.findall(r"\d+", data)]
    return nums[0], nums[1]


if __name__ == "__main__":
    assert solve(9, 25) == 32
    assert solve(10, 1618) == 8317
    assert solve(13, 7999) == 146373
    assert solve(17, 1104) == 2764
    assert solve(21, 6111) == 54718
    assert solve(30, 5807) == 37305

    data = get_data(day=9, year=2018)
    num_players, last_marble = parse_input(data)
    print(solve(num_players, last_marble * 100))
