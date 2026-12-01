from collections import defaultdict, deque
from aocd import get_data

TRILLION = 1_000_000_000_000


def parse_reactions(text: str) -> dict[str, tuple[int, list[tuple[int, str]]]]:
    reactions: dict[str, tuple[int, list[tuple[int, str]]]] = {}
    for line in text.strip().splitlines():
        lhs, rhs = line.split(" => ")
        out_qty_str, out_chem = rhs.split()
        inputs = []
        for part in lhs.split(", "):
            qty_str, chem = part.split()
            inputs.append((int(qty_str), chem))
        reactions[out_chem] = (int(out_qty_str), inputs)
    return reactions


def topo_order(
    reactions: dict[str, tuple[int, list[tuple[int, str]]]]
) -> list[str]:
    indegree: dict[str, int] = defaultdict(int)
    for chem, (_, inputs) in reactions.items():
        indegree.setdefault(chem, 0)
        for _, inp_chem in inputs:
            indegree[inp_chem] += 1

    q = deque(chem for chem, deg in indegree.items() if deg == 0)
    order: list[str] = []
    while q:
        chem = q.popleft()
        order.append(chem)
        if chem == "ORE":
            continue
        _, inputs = reactions[chem]
        for _, inp_chem in inputs:
            indegree[inp_chem] -= 1
            if indegree[inp_chem] == 0:
                q.append(inp_chem)
    assert len(order) == len(indegree), "Cycle detected in reactions!"
    return order


def ore_for_fuel(
    reactions: dict[str, tuple[int, list[tuple[int, str]]]],
    order: list[str],
    fuel_qty: int,
) -> int:
    needed: dict[str, int] = defaultdict(int)
    needed["FUEL"] = fuel_qty
    for chem in order:
        if chem == "ORE":
            continue
        req = needed[chem]
        if req <= 0:
            continue
        out_qty, inputs = reactions[chem]
        batches = (req + out_qty - 1) // out_qty
        for inp_qty, inp_chem in inputs:
            needed[inp_chem] += batches * inp_qty
    return needed["ORE"]


def solve(data: str, ore_budget: int = TRILLION) -> int:
    reactions = parse_reactions(data)
    order = topo_order(reactions)

    lo = 0
    hi = 1
    while ore_for_fuel(reactions, order, hi) <= ore_budget:
        lo = hi
        hi *= 2

    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if ore_for_fuel(reactions, order, mid) <= ore_budget:
            lo = mid
        else:
            hi = mid

    return lo


def _test_examples() -> None:
    examples = [
        (
            """157 ORE => 5 NZVS
165 ORE => 6 DCFZ
44 XJWVT, 5 KHKGT, 1 QDVJ, 29 NZVS, 9 GPVTF, 48 HKGWZ => 1 FUEL
12 HKGWZ, 1 GPVTF, 8 PSHF => 9 QDVJ
179 ORE => 7 PSHF
177 ORE => 5 HKGWZ
7 DCFZ, 7 PSHF => 2 XJWVT
165 ORE => 2 GPVTF
3 DCFZ, 7 NZVS, 5 HKGWZ, 10 PSHF => 8 KHKGT""",
            82892753,
        ),
        (
            """2 VPVL, 7 FWMGM, 2 CXFTF, 11 MNCFX => 1 STKFG
17 NVRVD, 3 JNWZP => 8 VPVL
53 STKFG, 6 MNCFX, 46 VJHF, 81 HVMC, 68 CXFTF, 25 GNMV => 1 FUEL
22 VJHF, 37 MNCFX => 5 FWMGM
139 ORE => 4 NVRVD
144 ORE => 7 JNWZP
5 MNCFX, 7 RFSQX, 2 FWMGM, 2 VPVL, 19 CXFTF => 3 HVMC
5 VJHF, 7 MNCFX, 9 VPVL, 37 CXFTF => 6 GNMV
145 ORE => 6 MNCFX
1 NVRVD => 8 CXFTF
1 VJHF, 6 MNCFX => 4 RFSQX
176 ORE => 6 VJHF""",
            5586022,
        ),
        (
            """171 ORE => 8 CNZTR
7 ZLQW, 3 BMBT, 9 XCVML, 26 XMNCP, 1 WPTQ, 2 MZWV, 1 RJRHP => 4 PLWSL
114 ORE => 4 BHXH
14 VRPVC => 6 BMBT
6 BHXH, 18 KTJDG, 12 WPTQ, 7 PLWSL, 31 FHTLT, 37 ZDVW => 1 FUEL
6 WPTQ, 2 BMBT, 8 ZLQW, 18 KTJDG, 1 XMNCP, 6 MZWV, 1 RJRHP => 6 FHTLT
15 XDBXC, 2 LTCX, 1 VRPVC => 6 ZLQW
13 WPTQ, 10 LTCX, 3 RJRHP, 14 XMNCP, 2 MZWV, 1 ZLQW => 1 ZDVW
5 BMBT => 4 WPTQ
189 ORE => 9 KTJDG
1 MZWV, 17 XDBXC, 3 XCVML => 2 XMNCP
12 VRPVC, 27 CNZTR => 2 XDBXC
15 KTJDG, 12 BHXH => 5 XCVML
3 BHXH, 2 VRPVC => 7 MZWV
121 ORE => 7 VRPVC
7 XCVML => 6 RJRHP
5 BHXH, 4 VRPVC => 5 LTCX""",
            460664,
        ),
    ]
    for i, (ex, expected) in enumerate(examples, 1):
        got = solve(ex)
        assert got == expected, f"Example {i}: got {got}, expected {expected}"
    print("All 3 Part 2 examples passed!")


if __name__ == "__main__":
    _test_examples()
    data = get_data(day=14, year=2019)
    print(solve(data))
