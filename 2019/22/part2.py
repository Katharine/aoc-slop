from aocd import get_data


def compose_shuffle(lines: list[str], deck_size: int) -> tuple[int, int]:
    """Return (a, b) such that one shuffle maps position x -> (a * x + b) % deck_size."""
    a, b = 1, 0
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line == "deal into new stack":
            a = (-a) % deck_size
            b = (-b - 1) % deck_size
        elif line.startswith("cut "):
            n = int(line.split()[-1])
            b = (b - n) % deck_size
        elif line.startswith("deal with increment "):
            n = int(line.split()[-1])
            a = (a * n) % deck_size
            b = (b * n) % deck_size
        else:
            raise ValueError(f"Unknown instruction: {line}")
    return a, b


def compose_affine(f2: tuple[int, int], f1: tuple[int, int], mod: int) -> tuple[int, int]:
    """Return f2(f1(x)) mod mod."""
    a2, b2 = f2
    a1, b1 = f1
    return (a2 * a1) % mod, (a2 * b1 + b2) % mod


def pow_affine(f: tuple[int, int], exp: int, mod: int) -> tuple[int, int]:
    """Return f^exp mod mod via binary exponentiation."""
    res = (1, 0)
    base = f
    e = exp
    while e > 0:
        if e & 1:
            res = compose_affine(base, res, mod)
        base = compose_affine(base, base, mod)
        e >>= 1
    return res


def invert_affine(f: tuple[int, int], mod: int) -> tuple[int, int]:
    """Return f^{-1} mod mod."""
    a, b = f
    a_inv = pow(a, -1, mod)
    return a_inv, (-a_inv * b) % mod


def solve(
    data: str,
    deck_size: int = 119315717514047,
    shuffles: int = 101741582076661,
    target_pos: int = 2020,
) -> int:
    f = compose_shuffle(data.splitlines(), deck_size)
    fk = pow_affine(f, shuffles, deck_size)
    fk_inv = invert_affine(fk, deck_size)
    card = (fk_inv[0] * target_pos + fk_inv[1]) % deck_size

    # Cross-check: apply forward fk to card
    assert (fk[0] * card + fk[1]) % deck_size == target_pos
    # Cross-check: invert first, then exponentiate
    f_inv_k = pow_affine(invert_affine(f, deck_size), shuffles, deck_size)
    assert f_inv_k == fk_inv
    return card


def _test() -> None:
    from part1 import simulate_deck

    # Test repeated shuffles against direct simulation on small deck
    prog = """deal into new stack
cut -2
deal with increment 7
cut 8
cut -4
deal with increment 7
cut 3
deal with increment 9
deal with increment 3
cut -1"""
    lines = prog.splitlines()
    deck = list(range(10))
    for k in range(1, 8):
        # Apply one shuffle to current deck
        perm = simulate_deck(lines, 10)
        # perm[i] is the card at position i after shuffling [0..9], so new_deck[i] = deck[perm[i]]
        deck = [deck[p] for p in perm]
        for pos in range(10):
            got = solve(prog, deck_size=10, shuffles=k, target_pos=pos)
            assert got == deck[pos], f"k={k}, pos={pos}: got {got}, expected {deck[pos]}"

    # Test against real input on Part 1 deck size
    data = get_data(day=22, year=2019)
    assert solve(data, deck_size=10007, shuffles=1, target_pos=2480) == 2019

    # Also test K=5 shuffles on deck size 10007 against direct simulation
    perm = simulate_deck(data.splitlines(), 10007)
    deck = list(range(10007))
    for _ in range(5):
        deck = [deck[p] for p in perm]
    assert solve(data, deck_size=10007, shuffles=5, target_pos=2020) == deck[2020]


if __name__ == "__main__":
    _test()
    data = get_data(day=22, year=2019)
    ans = solve(data)
    # Cross-check with closed-form geometric series
    M = 119315717514047
    K = 101741582076661
    a, b = compose_shuffle(data.splitlines(), M)
    ak = pow(a, K, M)
    bk = b * (ak - 1) * pow(a - 1, -1, M) % M
    ans_closed = (2020 - bk) * pow(ak, -1, M) % M
    assert ans == ans_closed, f"Closed-form mismatch: {ans} != {ans_closed}"
    print(ans)
