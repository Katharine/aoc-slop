import re
from aocd import get_data

TOKEN_RE = re.compile(r"\d+|[+*()]")


def evaluate(expr: str) -> int:
    tokens = TOKEN_RE.findall(expr)
    pos = 0

    def parse_mul() -> int:
        nonlocal pos
        val = parse_add()
        while pos < len(tokens) and tokens[pos] == "*":
            pos += 1
            val *= parse_add()
        return val

    def parse_add() -> int:
        nonlocal pos
        val = parse_atom()
        while pos < len(tokens) and tokens[pos] == "+":
            pos += 1
            val += parse_atom()
        return val

    def parse_atom() -> int:
        nonlocal pos
        tok = tokens[pos]
        if tok == "(":
            pos += 1
            val = parse_mul()
            assert tokens[pos] == ")"
            pos += 1
            return val
        pos += 1
        return int(tok)

    result = parse_mul()
    assert pos == len(tokens)
    return result


def solve(data: str) -> int:
    return sum(evaluate(line) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    examples = [
        ("1 + 2 * 3 + 4 * 5 + 6", 231),
        ("1 + (2 * 3) + (4 * (5 + 6))", 51),
        ("2 * 3 + (4 * 5)", 46),
        ("5 + (8 * 3 + 9 + 3 * 4 * 3)", 1445),
        ("5 * 9 * (7 * 3 * 3 + 9 * 3 + (8 + 6 * 4))", 669060),
        ("((2 + 4 * 9) * (6 + 9 * 8 + 6) + 6) + 2 + 4 * 2", 23340),
    ]
    for expr, expected in examples:
        got = evaluate(expr)
        assert got == expected, f"{expr}: expected {expected}, got {got}"

    data = get_data(day=18, year=2020)
    print(solve(data))
