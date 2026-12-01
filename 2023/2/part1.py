import re
from aocd import get_data

LIMITS = {"red": 12, "green": 13, "blue": 14}


def solve(data: str) -> int:
    total = 0
    for line in data.strip().splitlines():
        header, reveals = line.split(": ", 1)
        game_id = int(header.split()[1])
        possible = True
        for subset in reveals.split("; "):
            for part in subset.split(", "):
                count_str, color = part.split()
                if int(count_str) > LIMITS[color]:
                    possible = False
                    break
            if not possible:
                break
        if possible:
            total += game_id
    return total


if __name__ == "__main__":
    example = """Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green
Game 2: 1 blue, 2 green; 3 green, 4 blue, 1 red; 1 green, 1 blue
Game 3: 8 green, 6 blue, 20 red; 5 blue, 4 red, 13 green; 5 green, 1 red
Game 4: 1 green, 3 red, 6 blue; 3 green, 6 red; 3 green, 15 blue, 14 red
Game 5: 6 red, 1 blue, 3 green; 2 blue, 1 red, 2 green"""
    assert solve(example) == 8, f"Expected 8, got {solve(example)}"
    data = get_data(day=2, year=2023)
    print(solve(data))
