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


def solve(data: str) -> int:
    circuit = parse_circuit(data)
    signal_a = evaluate_wire(circuit, "a")
    circuit["b"] = [str(signal_a)]
    return evaluate_wire(circuit, "a")


if __name__ == "__main__":
    example = """10 -> b
b LSHIFT 1 -> a"""
    # First run: b=10 -> a=20; second run: b=20 -> a=40
    assert solve(example) == 40

    data = get_data(day=7, year=2015)
    print(solve(data))
