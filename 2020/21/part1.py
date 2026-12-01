from collections import Counter
from aocd import get_data


def parse(data: str):
    foods = []
    for line in data.strip().splitlines():
        if " (contains " in line:
            ing_part, all_part = line.split(" (contains ")
            ingredients = ing_part.split()
            allergens = all_part.rstrip(")").split(", ")
        else:
            ingredients = line.split()
            allergens = []
        foods.append((ingredients, allergens))
    return foods


def solve(data: str) -> int:
    foods = parse(data)
    candidates: dict[str, set[str]] = {}
    counts = Counter()

    for ingredients, allergens in foods:
        ing_set = set(ingredients)
        counts.update(ingredients)
        for allergen in allergens:
            if allergen not in candidates:
                candidates[allergen] = set(ing_set)
            else:
                candidates[allergen] &= ing_set

    possibly_allergenic = set().union(*candidates.values()) if candidates else set()
    return sum(count for ing, count in counts.items() if ing not in possibly_allergenic)


if __name__ == "__main__":
    example = """mxmxvkd kfcds sqjhc nhms (contains dairy, fish)
trh fvjkl sbzzf mxmxvkd (contains dairy)
sqjhc fvjkl (contains soy)
sqjhc mxmxvkd sbzzf (contains fish)"""
    assert solve(example) == 5, f"Example failed: {solve(example)}"

    data = get_data(day=21, year=2020)
    print(solve(data))
