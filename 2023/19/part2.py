from math import prod
from aocd import get_data

EXAMPLE = """px{a<2006:qkq,m>2090:A,rfg}
pv{a>1716:R,A}
lnx{m>1548:A,A}
rfg{s<537:gd,x>2440:R,A}
qs{s>3448:A,lnx}
qkq{x<1416:A,crn}
crn{x>2662:A,R}
in{s<1351:px,qqz}
qqz{s>2770:qs,m<1801:hdj,R}
gd{a>3333:R,R}
hdj{m>838:A,pv}

{x=787,m=2655,a=1222,s=2876}
{x=1679,m=44,a=2067,s=496}
{x=2036,m=264,a=79,s=2244}
{x=2461,m=1339,a=466,s=291}
{x=2127,m=1623,a=2188,s=1013}"""


def parse_workflows(data: str):
    wf_block = data.strip().split("\n\n")[0]
    workflows = {}
    for line in wf_block.splitlines():
        name, rest = line[:-1].split("{")
        rules = []
        for r in rest.split(","):
            if ":" in r:
                cond, dest = r.split(":")
                cat = cond[0]
                op = cond[1]
                val = int(cond[2:])
                rules.append((cat, op, val, dest))
            else:
                rules.append((None, None, None, r))
        workflows[name] = rules
    return workflows


def count_combinations(workflows, wf: str, ranges: dict[str, tuple[int, int]], target: str = "A") -> int:
    if wf == "A":
        return prod(hi - lo + 1 for lo, hi in ranges.values()) if target == "A" else 0
    if wf == "R":
        return prod(hi - lo + 1 for lo, hi in ranges.values()) if target == "R" else 0

    total = 0
    cur = dict(ranges)
    for cat, op, val, dest in workflows[wf]:
        if cat is None:
            total += count_combinations(workflows, dest, cur, target)
            break

        lo, hi = cur[cat]
        if op == "<":
            match_range = (lo, min(hi, val - 1))
            rest_range = (max(lo, val), hi)
        else:
            match_range = (max(lo, val + 1), hi)
            rest_range = (lo, min(hi, val))

        if match_range[0] <= match_range[1]:
            nxt = dict(cur)
            nxt[cat] = match_range
            total += count_combinations(workflows, dest, nxt, target)

        if rest_range[0] <= rest_range[1]:
            cur[cat] = rest_range
        else:
            break
    return total


def solve(data: str) -> int:
    workflows = parse_workflows(data)
    init = {c: (1, 4000) for c in "xmas"}
    accepted = count_combinations(workflows, "in", init, "A")
    rejected = count_combinations(workflows, "in", init, "R")
    assert accepted + rejected == 4000**4
    return accepted


if __name__ == "__main__":
    assert solve(EXAMPLE) == 167409079868000
    print(solve(get_data(day=19, year=2023)))
