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


def solve(data: str) -> str:
    foods = parse(data)
    candidates: dict[str, set[str]] = {}

    for ingredients, allergens in foods:
        ing_set = set(ingredients)
        for allergen in allergens:
            if allergen not in candidates:
                candidates[allergen] = set(ing_set)
            else:
                candidates[allergen] &= ing_set

    resolved: dict[str, str] = {}
    while len(resolved) < len(candidates):
        progress = False
        for allergen, ings in candidates.items():
            if allergen not in resolved and len(ings) == 1:
                ing = next(iter(ings))
                resolved[allergen] = ing
                for other_allergen, other_ings in candidates.items():
                    if other_allergen != allergen:
                        other_ings.discard(ing)
                progress = True
        if not progress:
            raise ValueError(f"Could not resolve uniquely: {candidates}")

    return ",".join(resolved[allergen] for allergen in sorted(resolved))


if __name__ == "__main__":
    example = """mxmxvkd kfcds sqjhc nhms (contains dairy, fish)
trh fvjkl sbzzf mxmxvkd (contains dairy)
sqjhc fvjkl (contains soy)
sqjhc mxmxvkd sbzzf (contains fish)"""
    assert solve(example) == "mxmxvkd,sqjhc,fvjkl", f"Example failed: {solve(example)}"

    data = get_data(day=21, year=2020)
    print(solve(data))
