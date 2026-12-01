import re
from aocd import get_data

TOKEN_RE = re.compile(r"\d+|[+*()]")


def evaluate(expr: str) -> int:
    tokens = TOKEN_RE.findall(expr)
    pos = 0

    def parse_expr() -> int:
        nonlocal pos
        val = parse_atom()
        while pos < len(tokens) and tokens[pos] in ("+", "*"):
            op = tokens[pos]
            pos += 1
            rhs = parse_atom()
            if op == "+":
                val += rhs
            else:
                val *= rhs
        return val

    def parse_atom() -> int:
        nonlocal pos
        tok = tokens[pos]
        if tok == "(":
            pos += 1
            val = parse_expr()
            assert tokens[pos] == ")"
            pos += 1
            return val
        pos += 1
        return int(tok)

    result = parse_expr()
    assert pos == len(tokens)
    return result


def solve(data: str) -> int:
    return sum(evaluate(line) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    examples = [
        ("1 + 2 * 3 + 4 * 5 + 6", 71),
        ("1 + (2 * 3) + (4 * (5 + 6))", 51),
        ("2 * 3 + (4 * 5)", 26),
        ("5 + (8 * 3 + 9 + 3 * 4 * 3)", 437),
        ("5 * 9 * (7 * 3 * 3 + 9 * 3 + (8 + 6 * 4))", 12240),
        ("((2 + 4 * 9) * (6 + 9 * 8 + 6) + 6) + 2 + 4 * 2", 13632),
    ]
    for expr, expected in examples:
        got = evaluate(expr)
        assert got == expected, f"{expr}: expected {expected}, got {got}"

    data = get_data(day=18, year=2020)
    print(solve(data))
