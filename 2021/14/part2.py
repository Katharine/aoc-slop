from collections import Counter
from aocd import get_data


def parse(data: str) -> tuple[str, dict[str, str]]:
    template, rules_block = data.strip().split("\n\n")
    rules = {}
    for line in rules_block.splitlines():
        pair, insert = line.split(" -> ")
        rules[pair] = insert
    return template, rules


def solve(data: str, steps: int = 40) -> int:
    template, rules = parse(data)
    pair_counts = Counter(template[i : i + 2] for i in range(len(template) - 1))
    elem_counts = Counter(template)

    for _ in range(steps):
        next_pairs: Counter[str] = Counter()
        for pair, count in pair_counts.items():
            if pair in rules:
                ins = rules[pair]
                next_pairs[pair[0] + ins] += count
                next_pairs[ins + pair[1]] += count
                elem_counts[ins] += count
            else:
                next_pairs[pair] += count
        pair_counts = next_pairs

    counts = elem_counts.values()
    return max(counts) - min(counts)


if __name__ == "__main__":
    example = """NNCB

CH -> B
HH -> N
CB -> H
NH -> C
HB -> C
HC -> B
HN -> C
NN -> C
BH -> H
NC -> B
NB -> B
BN -> B
BB -> N
BC -> B
CC -> N
CN -> C"""
    assert solve(example, 40) == 2188189693529, f"Expected 2188189693529, got {solve(example, 40)}"

    data = get_data(day=14, year=2021)
    print(solve(data, 40))
