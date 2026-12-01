import re
from collections import defaultdict
from aocd import get_data

TOKEN_RE = re.compile(r"e|[A-Z][a-z]?")


def tokenize(s: str) -> list[str]:
    tokens = TOKEN_RE.findall(s)
    assert "".join(tokens) == s, f"Failed to tokenize: {s}"
    return tokens


def parse(text: str) -> tuple[list[tuple[str, list[str]]], list[str]]:
    blocks = text.strip().split("\n\n")
    rules = []
    for line in blocks[0].splitlines():
        src, dst = line.split(" => ")
        rules.append((src, tokenize(dst)))
    molecule = tokenize(blocks[1].strip())
    return rules, molecule


def solve_cyk(text: str) -> int:
    rules, tokens = parse(text)
    n = len(tokens)

    # Convert grammar to binary + unit rules with derivation step costs.
    # Original rule A -> X1 X2 ... Xk costs 1 step.
    # For k > 2, binarize with cost 1 on the top production and 0 on helper productions.
    unit_rules: dict[str, list[tuple[str, int]]] = defaultdict(list)
    binary_rules: dict[tuple[str, str], list[tuple[str, int]]] = defaultdict(list)
    helper_id = 0
    # Deduplicate helper tails to keep grammar small
    tail_to_helper: dict[tuple[str, ...], str] = {}

    def get_helper(seq: tuple[str, ...]) -> str:
        nonlocal helper_id
        if len(seq) == 1:
            return seq[0]
        if seq in tail_to_helper:
            return tail_to_helper[seq]
        helper_id += 1
        name = f"#{helper_id}"
        tail_to_helper[seq] = name
        right = get_helper(seq[1:])
        binary_rules[(seq[0], right)].append((name, 0))
        return name

    for lhs, rhs in rules:
        if len(rhs) == 1:
            unit_rules[rhs[0]].append((lhs, 1))
        elif len(rhs) == 2:
            binary_rules[(rhs[0], rhs[1])].append((lhs, 1))
        else:
            right = get_helper(tuple(rhs[1:]))
            binary_rules[(rhs[0], right)].append((lhs, 1))

    # Index binary rules by left symbol for fast lookup
    by_left: dict[str, list[tuple[str, str, int]]] = defaultdict(list)
    for (a, b), outputs in binary_rules.items():
        for lhs, cost in outputs:
            by_left[a].append((b, lhs, cost))

    # dp[i][j] maps symbol -> min steps to derive tokens[i:j]
    dp: list[list[dict[str, int]]] = [[{} for _ in range(n + 1)] for _ in range(n)]

    def apply_unit_closure(cell: dict[str, int]) -> None:
        if not unit_rules:
            return
        changed = True
        while changed:
            changed = False
            for sym, cost in list(cell.items()):
                for lhs, ucost in unit_rules.get(sym, ()):
                    nc = cost + ucost
                    if nc < cell.get(lhs, 10**9):
                        cell[lhs] = nc
                        changed = True

    for i in range(n):
        dp[i][i + 1][tokens[i]] = 0
        apply_unit_closure(dp[i][i + 1])

    # Track for each i the non-empty end positions k > i where dp[i][k] has a symbol in by_left
    valid_splits: list[list[int]] = [[] for _ in range(n)]
    for i in range(n):
        if any(s in by_left for s in dp[i][i + 1]):
            valid_splits[i].append(i + 1)

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length
            cell = dp[i][j]
            for k in valid_splits[i]:
                if k >= j:
                    break
                right_cell = dp[k][j]
                if not right_cell:
                    continue
                left_cell = dp[i][k]
                for a, ca in left_cell.items():
                    transitions = by_left.get(a)
                    if not transitions:
                        continue
                    for b, lhs, cost in transitions:
                        cb = right_cell.get(b)
                        if cb is not None:
                            nc = ca + cb + cost
                            prev = cell.get(lhs)
                            if prev is None or nc < prev:
                                cell[lhs] = nc
            if cell:
                apply_unit_closure(cell)
                if any(s in by_left for s in cell):
                    valid_splits[i].append(j)

    ans = dp[0][n].get("e")
    if ans is None:
        raise ValueError("Target molecule cannot be derived from 'e'")
    return ans


def solve(text: str) -> int:
    return solve_cyk(text)


if __name__ == "__main__":
    ex1 = "e => H\ne => O\nH => HO\nH => OH\nO => HH\n\nHOH"
    assert solve(ex1) == 3, solve(ex1)
    ex2 = "e => H\ne => O\nH => HO\nH => OH\nO => HH\n\nHOHOHO"
    assert solve(ex2) == 6, solve(ex2)

    data = get_data(day=19, year=2015)
    ans = solve(data)
    rules, tokens = parse(data)
    formula = len(tokens) - tokens.count("Rn") - tokens.count("Ar") - 2 * tokens.count("Y") - 1
    print(f"CYK: {ans}, Formula: {formula}, Tokens: {len(tokens)}")
    assert ans == formula
    print(ans)
