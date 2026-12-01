from functools import lru_cache
from aocd import get_data

MASK = 0xFFFF


def parse_circuit(data: str) -> dict[str, list[str]]:
    circuit: dict[str, list[str]] = {}
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        expr, target = line.split(" -> ")
        circuit[target] = expr.split()
    return circuit


def evaluate_wire(circuit: dict[str, list[str]], wire: str) -> int:
    @lru_cache(maxsize=None)
    def eval_token(token: str) -> int:
        if token.isdigit():
            return int(token) & MASK
        tokens = circuit[token]
        if len(tokens) == 1:
            return eval_token(tokens[0]) & MASK
        if len(tokens) == 2:
            op, arg = tokens
            if op == "NOT":
                return (~eval_token(arg)) & MASK
            raise ValueError(f"Unknown unary op: {op}")
        if len(tokens) == 3:
            left, op, right = tokens
            a = eval_token(left)
            b = eval_token(right)
            if op == "AND":
                return (a & b) & MASK
            if op == "OR":
                return (a | b) & MASK
            if op == "LSHIFT":
                return (a << b) & MASK
            if op == "RSHIFT":
                return (a >> b) & MASK
            raise ValueError(f"Unknown binary op: {op}")
        raise ValueError(f"Unexpected expression: {tokens}")

    return eval_token(wire)


def solve(data: str, wire: str = "a") -> int:
    circuit = parse_circuit(data)
    return evaluate_wire(circuit, wire)


if __name__ == "__main__":
    example = """123 -> x
456 -> y
x AND y -> d
x OR y -> e
x LSHIFT 2 -> f
y RSHIFT 2 -> g
NOT x -> h
NOT y -> i"""
    expected = {
        "d": 72,
        "e": 507,
        "f": 492,
        "g": 114,
        "h": 65412,
        "i": 65079,
        "x": 123,
        "y": 456,
    }
    ex_circuit = parse_circuit(example)
    for w, val in expected.items():
        got = evaluate_wire(ex_circuit, w)
        assert got == val, f"wire {w}: expected {val}, got {got}"

    data = get_data(day=7, year=2015)
    print(solve(data))
