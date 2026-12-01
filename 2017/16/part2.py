from aocd import get_data


def parse_moves(moves_str: str):
    moves = []
    for move in moves_str.strip().split(","):
        if not move:
            continue
        kind = move[0]
        if kind == "s":
            moves.append(("s", int(move[1:]), 0))
        elif kind == "x":
            a, b = map(int, move[1:].split("/"))
            moves.append(("x", a, b))
        elif kind == "p":
            a, b = move[1:].split("/")
            moves.append(("p", a, b))
        else:
            raise ValueError(f"Unknown move: {move}")
    return moves


def dance_once(moves, programs: str) -> str:
    progs = list(programs)
    n = len(progs)
    for kind, a, b in moves:
        if kind == "s":
            x = a % n
            if x:
                progs = progs[-x:] + progs[:-x]
        elif kind == "x":
            progs[a], progs[b] = progs[b], progs[a]
        elif kind == "p":
            ia, ib = progs.index(a), progs.index(b)
            progs[ia], progs[ib] = progs[ib], progs[ia]
    return "".join(progs)


def perm_compose(p: list[int], q: list[int]) -> list[int]:
    """Return p o q, i.e., (p o q)[i] = p[q[i]]."""
    return [p[q[i]] for i in range(len(p))]


def perm_pow(p: list[int], exp: int) -> list[int]:
    n = len(p)
    res = list(range(n))
    base = p[:]
    while exp > 0:
        if exp & 1:
            res = perm_compose(res, base)
        base = perm_compose(base, base)
        exp >>= 1
    return res


def dance_many_algebraic(
    moves_str: str, repeats: int, programs: str = "abcdefghijklmnop"
) -> str:
    """Position moves (s, x) and partner moves (p) commute, so one dance is
    f -> sigma o f o pi, and N dances from id gives sigma^N o pi^N."""
    n = len(programs)
    idx_of = {ch: i for i, ch in enumerate(programs)}

    # pi[i] = original position that moves to position i after one dance's s/x moves
    pi = list(range(n))
    # sigma[v] = new value index that original value index v becomes after one dance's p moves
    # Specifically, pA/B swaps the labels A and B: label_map[x] = new label for x.
    sigma = list(range(n))

    for kind, a, b in parse_moves(moves_str):
        if kind == "s":
            x = a % n
            if x:
                pi = pi[-x:] + pi[:-x]
        elif kind == "x":
            pi[a], pi[b] = pi[b], pi[a]
        elif kind == "p":
            va, vb = idx_of[a], idx_of[b]
            # Swap which labels map to va and vb (left-compose by transposition (va, vb))
            for i in range(n):
                if sigma[i] == va:
                    sigma[i] = vb
                elif sigma[i] == vb:
                    sigma[i] = va

    pi_n = perm_pow(pi, repeats)
    sigma_n = perm_pow(sigma, repeats)
    combined = perm_compose(sigma_n, pi_n)
    return "".join(programs[i] for i in combined)


def dance_many_cycle(
    moves_str: str, repeats: int, programs: str = "abcdefghijklmnop"
) -> str:
    moves = parse_moves(moves_str)
    seen = {programs: 0}
    states = [programs]
    cur = programs
    for step in range(1, repeats + 1):
        cur = dance_once(moves, cur)
        if cur in seen:
            cycle_start = seen[cur]
            cycle_len = step - cycle_start
            return states[cycle_start + (repeats - cycle_start) % cycle_len]
        seen[cur] = step
        states.append(cur)
    return cur


def main() -> None:
    # Verify example from Part 1 & Part 2
    assert dance_many_algebraic("s1,x3/4,pe/b", 1, "abcde") == "baedc"
    assert dance_many_algebraic("s1,x3/4,pe/b", 2, "abcde") == "ceadb"
    assert dance_many_cycle("s1,x3/4,pe/b", 2, "abcde") == "ceadb"
    for k in range(1, 20):
        assert dance_many_algebraic("s1,x3/4,pe/b", k, "abcde") == dance_many_cycle(
            "s1,x3/4,pe/b", k, "abcde"
        )

    data = get_data(day=16, year=2017)
    ans_alg = dance_many_algebraic(data, 1_000_000_000)
    ans_cyc = dance_many_cycle(data, 1_000_000_000)
    assert ans_alg == ans_cyc, f"Mismatch: {ans_alg} != {ans_cyc}"
    print(ans_alg)


if __name__ == "__main__":
    main()
