from functools import cache
import re
from aocd import get_data

LINE_RE = re.compile(r"^(.+?) bags contain (.+)\.$")
ITEM_RE = re.compile(r"^(\d+) (.+?) bags?$")


def parse_rules(text: str) -> dict[str, list[tuple[int, str]]]:
    rules: dict[str, list[tuple[int, str]]] = {}
    for line in text.strip().splitlines():
        m = LINE_RE.match(line)
        assert m, f"Unmatched line: {line!r}"
        outer, rest = m.groups()
        assert outer not in rules, f"Duplicate rule for {outer}"
        if rest == "no other bags":
            rules[outer] = []
        else:
            contents = []
            for part in rest.split(", "):
                im = ITEM_RE.match(part)
                assert im, f"Unmatched item {part!r} in line {line!r}"
                contents.append((int(im.group(1)), im.group(2)))
            rules[outer] = contents
    return rules


def solve(text: str) -> int:
    rules = parse_rules(text)

    @cache
    def count_inside(color: str) -> int:
        return sum(count * (1 + count_inside(inner)) for count, inner in rules[color])

    return count_inside("shiny gold")


EXAMPLE_1 = """\
light red bags contain 1 bright white bag, 2 muted yellow bags.
dark orange bags contain 3 bright white bags, 4 muted yellow bags.
bright white bags contain 1 shiny gold bag.
muted yellow bags contain 2 shiny gold bags, 9 faded blue bags.
shiny gold bags contain 1 dark olive bag, 2 vibrant plum bags.
dark olive bags contain 3 faded blue bags, 4 dotted black bags.
vibrant plum bags contain 5 faded blue bags, 6 dotted black bags.
faded blue bags contain no other bags.
dotted black bags contain no other bags.
"""

EXAMPLE_2 = """\
shiny gold bags contain 2 dark red bags.
dark red bags contain 2 dark orange bags.
dark orange bags contain 2 dark yellow bags.
dark yellow bags contain 2 dark green bags.
dark green bags contain 2 dark blue bags.
dark blue bags contain 2 dark violet bags.
dark violet bags contain no other bags.
"""

if __name__ == "__main__":
    assert solve(EXAMPLE_1) == 32, f"Expected 32, got {solve(EXAMPLE_1)}"
    assert solve(EXAMPLE_2) == 126, f"Expected 126, got {solve(EXAMPLE_2)}"
    data = get_data(day=7, year=2020)
    print(solve(data))
