from functools import lru_cache
from aocd import get_data


def parse(data: str):
    rules_part, messages_part = data.strip().split("\n\n")
    rules = {}
    for line in rules_part.splitlines():
        rid_str, rhs = line.split(": ")
        rid = int(rid_str)
        if rhs.startswith('"'):
            rules[rid] = rhs[1:-1]
        else:
            alts = []
            for alt in rhs.split(" | "):
                alts.append(tuple(int(x) for x in alt.split()))
            rules[rid] = alts
    messages = messages_part.splitlines()
    return rules, messages


def matches_rule0(rules, msg: str) -> bool:
    n = len(msg)

    @lru_cache(maxsize=None)
    def match(rid: int, pos: int) -> frozenset[int]:
        rule = rules[rid]
        if isinstance(rule, str):
            if pos < n and msg[pos] == rule:
                return frozenset((pos + 1,))
            return frozenset()
        ends = set()
        for seq in rule:
            positions = {pos}
            for sub_rid in seq:
                next_positions = set()
                for p in positions:
                    next_positions.update(match(sub_rid, p))
                positions = next_positions
                if not positions:
                    break
            ends.update(positions)
        return frozenset(ends)

    return n in match(0, 0)


def solve(data: str) -> int:
    rules, messages = parse(data)
    return sum(1 for msg in messages if matches_rule0(rules, msg))


if __name__ == "__main__":
    example1 = """0: 1 2
1: "a"
2: 1 3 | 3 1
3: "b"

aab
aba
aaa
abb"""
    assert solve(example1) == 2

    example2 = """0: 4 1 5
1: 2 3 | 3 2
2: 4 4 | 5 5
3: 4 5 | 5 4
4: "a"
5: "b"

ababbb
bababa
abbbab
aaabbb
aaaabbb"""
    assert solve(example2) == 2

    data = get_data(day=19, year=2020)
    print(solve(data))
