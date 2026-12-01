import re
from aocd import get_data

EXAMPLE = """Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8
Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3"""


def parse(data: str) -> list[tuple[int, int, int, int, int]]:
    ingredients = []
    for line in data.strip().splitlines():
        nums = [int(x) for x in re.findall(r"-?\d+", line)]
        ingredients.append(tuple(nums))
    return ingredients


def compositions(n: int, total: int):
    if n == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for rest in compositions(n - 1, total - x):
            yield (x, *rest)


def solve(data: str, total: int = 100, target_calories: int = 500) -> int:
    ingredients = parse(data)
    best = 0
    for amounts in compositions(len(ingredients), total):
        calories = sum(a * ing[4] for a, ing in zip(amounts, ingredients))
        if calories != target_calories:
            continue
        score = 1
        for prop_idx in range(4):
            val = sum(a * ing[prop_idx] for a, ing in zip(amounts, ingredients))
            if val <= 0:
                score = 0
                break
            score *= val
        if score > best:
            best = score
    return best


if __name__ == "__main__":
    assert solve(EXAMPLE) == 57600000, f"Expected 57600000, got {solve(EXAMPLE)}"
    data = get_data(day=15, year=2015)
    print(solve(data))
