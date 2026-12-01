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


def solve(data: str, patch: bool = True) -> int:
    rules, messages = parse(data)
    if patch:
        rules[8] = [(42,), (42, 8)]
        rules[11] = [(42, 31), (42, 11, 31)]
    return sum(1 for msg in messages if matches_rule0(rules, msg))


if __name__ == "__main__":
    example = """42: 9 14 | 10 1
9: 14 27 | 1 26
10: 23 14 | 28 1
1: "a"
11: 42 31
5: 1 14 | 15 1
19: 14 1 | 14 14
12: 24 14 | 19 1
16: 15 1 | 14 14
31: 14 17 | 1 13
6: 14 14 | 1 14
2: 1 24 | 14 4
0: 8 11
13: 14 3 | 1 12
15: 1 | 14
17: 14 2 | 1 7
23: 25 1 | 22 14
28: 16 1
4: 1 1
20: 14 14 | 1 15
3: 5 14 | 16 1
27: 1 6 | 14 18
14: "b"
21: 14 1 | 1 14
25: 1 1 | 1 14
22: 14 14
8: 42
26: 14 22 | 1 20
18: 15 15
7: 14 5 | 1 21
24: 14 1

abbbbbabbbaaaababbaabbbbabababbbabbbbbbabaaaa
bbabbbbaabaabba
babbbbaabbbbbabbbbbbaabaaabaaa
aaabbbbbbaaaabaababaabababbabaaabbababababaaa
bbbbbbbaaaabbbbaaabbabaaa
bbbababbbbaaaaaaaabbababaaababaabab
ababaaaaaabaaab
ababaaaaabbbaba
baabbaaaabbaaaababbaababb
abbbbabbbbaaaababbbbbbaaaababb
aaaaabbaabaaaaababaa
aaaabbaaaabbaaa
aaaabbaabbaaaaaaabbbabbbaaabbaabaaa
babaaabbbaaabaababbaabababaaab
aabbbbbaabbbaaaaaabbbbbababaaaaabbaaabba"""
    assert solve(example, patch=False) == 3
    assert solve(example, patch=True) == 12

    data = get_data(day=19, year=2020)
    print(solve(data, patch=True))
