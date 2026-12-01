from aocd import get_data


def compose_shuffle(lines: list[str], deck_size: int) -> tuple[int, int]:
    """Return (a, b) such that card at position x moves to (a * x + b) % deck_size."""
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


def simulate_deck(lines: list[str], deck_size: int) -> list[int]:
    deck = list(range(deck_size))
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line == "deal into new stack":
            deck.reverse()
        elif line.startswith("cut "):
            n = int(line.split()[-1]) % deck_size
            deck = deck[n:] + deck[:n]
        elif line.startswith("deal with increment "):
            n = int(line.split()[-1])
            new_deck = [0] * deck_size
            for i, card in enumerate(deck):
                new_deck[(i * n) % deck_size] = card
            deck = new_deck
        else:
            raise ValueError(f"Unknown instruction: {line}")
    return deck


def solve(data: str, deck_size: int = 10007, card: int = 2019) -> int:
    a, b = compose_shuffle(data.splitlines(), deck_size)
    return (a * card + b) % deck_size


def _test() -> None:
    examples = [
        (
            """deal with increment 7
deal into new stack
deal into new stack""",
            [0, 3, 6, 9, 2, 5, 8, 1, 4, 7],
        ),
        (
            """cut 6
deal with increment 7
deal into new stack""",
            [3, 0, 7, 4, 1, 8, 5, 2, 9, 6],
        ),
        (
            """deal with increment 7
deal with increment 9
cut -2""",
            [6, 3, 0, 7, 4, 1, 8, 5, 2, 9],
        ),
        (
            """deal into new stack
cut -2
deal with increment 7
cut 8
cut -4
deal with increment 7
cut 3
deal with increment 9
deal with increment 3
cut -1""",
            [9, 2, 5, 8, 1, 4, 7, 0, 3, 6],
        ),
    ]
    for idx, (prog, expected) in enumerate(examples, 1):
        lines = prog.splitlines()
        sim = simulate_deck(lines, 10)
        assert sim == expected, f"Example {idx} sim mismatch: {sim} != {expected}"
        a, b = compose_shuffle(lines, 10)
        reconstructed = [0] * 10
        for card in range(10):
            reconstructed[(a * card + b) % 10] = card
        assert reconstructed == expected, f"Example {idx} affine mismatch: {reconstructed} != {expected}"


if __name__ == "__main__":
    _test()
    data = get_data(day=22, year=2019)
    ans = solve(data)
    sim_pos = simulate_deck(data.splitlines(), 10007).index(2019)
    assert ans == sim_pos, f"Mismatch between affine ({ans}) and simulation ({sim_pos})"
    print(ans)
