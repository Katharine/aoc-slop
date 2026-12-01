# Advent of Code 2020 - Day 21: Allergen Assessment

## Part 1

Each food lists its ingredients along with zero or more allergens it is known to contain. Because each allergen is found in exactly one ingredient, and whenever an allergen is listed for a food its corresponding ingredient must appear in that food's ingredient list, the set of candidate ingredients for any allergen $a$ is the intersection of the ingredient sets of all foods that list $a$.

Any ingredient that does not appear in the candidate set of any allergen cannot possibly contain any listed allergen. Counting the total number of occurrences of all such safe ingredients across every food yields the Part 1 answer (`2389`).

- Implementation: [`part1.py`](part1.py)

## Part 2

Starting from the per-allergen candidate sets computed via set intersection, we iteratively find any allergen with a single remaining candidate ingredient, assign that ingredient to the allergen, and eliminate it from all other allergens' candidate sets until every allergen is uniquely matched.

Sorting the allergens alphabetically and joining their corresponding ingredients with commas produces the canonical dangerous ingredient list (`fsr,skrxt,lqbcg,mgbv,dvjrrkv,ndnlm,xcljh,zbhp`).

- Implementation: [`part2.py`](part2.py)
