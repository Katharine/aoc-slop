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


def parse(data: str):
    wf_block, parts_block = data.strip().split("\n\n")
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

    parts = []
    for line in parts_block.splitlines():
        part = {}
        for item in line[1:-1].split(","):
            k, v = item.split("=")
            part[k] = int(v)
        parts.append(part)
    return workflows, parts


def solve(data: str) -> int:
    workflows, parts = parse(data)
    total = 0
    for part in parts:
        wf = "in"
        while wf not in ("A", "R"):
            for cat, op, val, dest in workflows[wf]:
                if cat is None:
                    wf = dest
                    break
                if (op == "<" and part[cat] < val) or (op == ">" and part[cat] > val):
                    wf = dest
                    break
        if wf == "A":
            total += sum(part.values())
    return total


if __name__ == "__main__":
    assert solve(EXAMPLE) == 19114
    print(solve(get_data(day=19, year=2023)))
