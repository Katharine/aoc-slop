from aocd import get_data


def solve(data: str) -> int:
    init_block, gates_block = data.strip().split("\n\n")
    values: dict[str, int] = {}
    for line in init_block.splitlines():
        wire, val = line.split(": ")
        values[wire] = int(val)

    gates: dict[str, tuple[str, str, str]] = {}
    for line in gates_block.splitlines():
        lhs, out = line.split(" -> ")
        a, op, b = lhs.split()
        gates[out] = (a, op, b)

    def eval_wire(w: str) -> int:
        if w in values:
            return values[w]
        a, op, b = gates[w]
        va = eval_wire(a)
        vb = eval_wire(b)
        if op == "AND":
            res = va & vb
        elif op == "OR":
            res = va | vb
        elif op == "XOR":
            res = va ^ vb
        else:
            raise ValueError(f"Unknown op: {op}")
        values[w] = res
        return res

    z_wires = sorted([w for w in set(values) | set(gates) if w.startswith("z")])
    ans = 0
    for i, w in enumerate(z_wires):
        ans |= eval_wire(w) << i
    return ans


if __name__ == "__main__":
    ex1 = """x00: 1
x01: 1
x02: 1
y00: 0
y01: 1
y02: 0

x00 AND y00 -> z00
x01 XOR y01 -> z01
x02 OR y02 -> z02"""
    assert solve(ex1) == 4, solve(ex1)

    ex2 = """x00: 1
x01: 0
x02: 1
x03: 1
x04: 0
y00: 1
y01: 1
y02: 1
y03: 1
y04: 1

ntg XOR fgs -> mjb
y02 OR x01 -> tnw
kwq OR kpj -> z05
x00 OR x03 -> fst
tgd XOR rvg -> z01
vdt OR tnw -> bfw
bfw AND frj -> z10
ffh OR nrd -> bqk
y00 AND y03 -> djm
y03 OR y00 -> psh
bqk OR frj -> z08
tnw OR fst -> frj
gnj AND tgd -> z11
bfw XOR mjb -> z00
x03 OR x00 -> vdt
gnj AND wpb -> z02
x04 AND y00 -> kjc
djm OR pbm -> qhw
nrd AND vdt -> hwm
kjc AND fst -> rvg
y04 OR y02 -> fgs
y01 AND x02 -> pbm
ntg OR kjc -> kwq
psh XOR fgs -> tgd
qhw XOR tgd -> z09
pbm OR djm -> kpj
x03 XOR y03 -> ffh
x00 XOR y04 -> ntg
bfw OR bqk -> z06
nrd XOR fgs -> wpb
frj XOR qhw -> z04
bqk OR frj -> z07
y03 OR x01 -> nrd
hwm AND bqk -> z03
tgd XOR rvg -> z12
tnw OR pbm -> gnj"""
    assert solve(ex2) == 2024, solve(ex2)

    data = get_data(day=24, year=2024)
    print(solve(data))
