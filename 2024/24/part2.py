import random
from aocd import get_data


def parse(data: str) -> tuple[dict[str, int], dict[str, tuple[str, str, str]]]:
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
    return values, gates


def evaluate(gates: dict[str, tuple[str, str, str]], x: int, y: int, n_bits: int) -> int:
    values: dict[str, int] = {}
    for i in range(n_bits):
        values[f"x{i:02d}"] = (x >> i) & 1
        values[f"y{i:02d}"] = (y >> i) & 1

    visiting: set[str] = set()

    def eval_wire(w: str) -> int:
        if w in values:
            return values[w]
        if w in visiting:
            raise ValueError(f"Cycle detected at {w}")
        visiting.add(w)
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
        visiting.remove(w)
        values[w] = res
        return res

    ans = 0
    for i in range(n_bits + 1):
        ans |= eval_wire(f"z{i:02d}") << i
    return ans


def solve(data: str) -> str:
    values, gates = parse(data)
    n_bits = sum(1 for w in values if w.startswith("x"))
    gates = dict(gates)

    def find_gate(a: str, op: str, b: str) -> str | None:
        target = {a, b}
        for out, (ga, gop, gb) in gates.items():
            if gop == op and {ga, gb} == target:
                return out
        return None

    def find_gates_with(inp: str, op: str) -> list[tuple[str, str]]:
        res = []
        for out, (ga, gop, gb) in gates.items():
            if gop == op:
                if ga == inp:
                    res.append((gb, out))
                elif gb == inp:
                    res.append((ga, out))
        return res

    swaps: list[tuple[str, str]] = []

    def do_swap(w1: str, w2: str) -> None:
        assert w1 != w2
        gates[w1], gates[w2] = gates[w2], gates[w1]
        swaps.append((w1, w2))

    # Bit 0: half adder
    s0 = find_gate("x00", "XOR", "y00")
    assert s0 is not None
    if s0 != "z00":
        do_swap(s0, "z00")
    carry = find_gate("x00", "AND", "y00")
    assert carry is not None

    # Bits 1 .. n_bits - 1: full adder
    for i in range(1, n_bits):
        xi = f"x{i:02d}"
        yi = f"y{i:02d}"
        zi = f"z{i:02d}"

        p = find_gate(xi, "XOR", yi)
        g = find_gate(xi, "AND", yi)
        assert p is not None and g is not None

        sum_wire = find_gate(p, "XOR", carry)
        if sum_wire is None:
            # Either p or carry was swapped. Check XOR gates involving carry or p.
            by_carry = find_gates_with(carry, "XOR")
            by_p = find_gates_with(p, "XOR")
            if len(by_carry) == 1:
                other, _ = by_carry[0]
                do_swap(p, other)
            elif len(by_p) == 1:
                other, _ = by_p[0]
                do_swap(carry, other)
                carry = other
            else:
                raise RuntimeError(
                    f"Ambiguous XOR mismatch at bit {i}: p={p}, carry={carry}, by_carry={by_carry}, by_p={by_p}"
                )
            p = find_gate(xi, "XOR", yi)
            g = find_gate(xi, "AND", yi)
            assert p is not None and g is not None
            sum_wire = find_gate(p, "XOR", carry)
            assert sum_wire is not None

        if sum_wire != zi:
            do_swap(sum_wire, zi)
            p = find_gate(xi, "XOR", yi)
            g = find_gate(xi, "AND", yi)
            assert p is not None and g is not None
            if carry == sum_wire:
                carry = zi
            elif carry == zi:
                carry = sum_wire

        r = find_gate(p, "AND", carry)
        assert r is not None, f"Missing AND({p}, {carry}) at bit {i}"

        next_carry = find_gate(g, "OR", r)
        if next_carry is None:
            by_r = find_gates_with(r, "OR")
            by_g = find_gates_with(g, "OR")
            if len(by_r) == 1:
                other, _ = by_r[0]
                do_swap(g, other)
            elif len(by_g) == 1:
                other, _ = by_g[0]
                do_swap(r, other)
            else:
                raise RuntimeError(
                    f"Ambiguous OR mismatch at bit {i}: g={g}, r={r}, by_r={by_r}, by_g={by_g}"
                )
            p = find_gate(xi, "XOR", yi)
            g = find_gate(xi, "AND", yi)
            assert p is not None and g is not None
            r = find_gate(p, "AND", carry)
            assert r is not None
            next_carry = find_gate(g, "OR", r)
            assert next_carry is not None

        carry = next_carry

    final_z = f"z{n_bits:02d}"
    if carry != final_z:
        do_swap(carry, final_z)

    # Verify the repaired circuit is a valid ripple-carry adder structurally and functionally
    verify_adder(gates, n_bits)

    swapped_wires = sorted(w for pair in swaps for w in pair)
    assert len(swaps) == 4, f"Expected 4 swaps, found {swaps}"
    assert len(set(swapped_wires)) == 8, f"Wires not distinct: {swaps}"
    return ",".join(swapped_wires)


def verify_adder(gates: dict[str, tuple[str, str, str]], n_bits: int) -> None:
    def find_gate(a: str, op: str, b: str) -> str | None:
        target = {a, b}
        for out, (ga, gop, gb) in gates.items():
            if gop == op and {ga, gb} == target:
                return out
        return None

    assert find_gate("x00", "XOR", "y00") == "z00"
    carry = find_gate("x00", "AND", "y00")
    assert carry is not None
    for i in range(1, n_bits):
        xi = f"x{i:02d}"
        yi = f"y{i:02d}"
        zi = f"z{i:02d}"
        p = find_gate(xi, "XOR", yi)
        g = find_gate(xi, "AND", yi)
        assert p is not None and g is not None
        assert find_gate(p, "XOR", carry) == zi
        r = find_gate(p, "AND", carry)
        assert r is not None
        carry = find_gate(g, "OR", r)
        assert carry is not None
    assert carry == f"z{n_bits:02d}"

    # Functional spot checks
    mask = (1 << n_bits) - 1
    rng = random.Random(42)
    test_cases = [
        (0, 0),
        (mask, 0),
        (0, mask),
        (mask, 1),
        (1, mask),
        (mask, mask),
    ]
    for i in range(n_bits):
        test_cases.append((1 << i, 0))
        test_cases.append((0, 1 << i))
        test_cases.append((1 << i, 1 << i))
        test_cases.append(((1 << i) - 1, 1))
    for _ in range(100):
        test_cases.append((rng.randrange(1 << n_bits), rng.randrange(1 << n_bits)))

    for x, y in test_cases:
        got = evaluate(gates, x, y, n_bits)
        assert got == x + y, f"Failed for {x} + {y}: got {got}, expected {x + y}"


if __name__ == "__main__":
    data = get_data(day=24, year=2024)
    print(solve(data))
