from collections import deque
import re
from aocd import get_data


def parse_input(text: str) -> tuple[int, tuple[tuple[int, int], ...]]:
    gens: dict[str, int] = {}
    chips: dict[str, int] = {}
    for floor, line in enumerate(text.strip().splitlines()):
        for elem in re.findall(r"(\w+) generator", line):
            gens[elem] = floor
        for elem in re.findall(r"(\w+)-compatible microchip", line):
            chips[elem] = floor
    assert set(gens.keys()) == set(chips.keys()), (gens, chips)
    pairs = tuple(sorted((gens[e], chips[e]) for e in gens))
    return 0, pairs


def is_valid(pairs: tuple[tuple[int, int], ...]) -> bool:
    gen_floors = 0
    for g, _ in pairs:
        gen_floors |= 1 << g
    for g, c in pairs:
        if g != c and (gen_floors & (1 << c)):
            return False
    return True


def solve(text: str) -> int:
    start_state = parse_input(text)
    n = len(start_state[1])
    goal = (3, ((3, 3),) * n)
    if start_state == goal:
        return 0

    visited = {start_state}
    queue = deque([(start_state, 0)])

    while queue:
        (elev, pairs), steps = queue.popleft()

        # Collect items on current floor: (pair_idx, kind) where kind 0=gen, 1=chip
        items = []
        min_floor = 3
        for idx, (g, c) in enumerate(pairs):
            if g < min_floor:
                min_floor = g
            if c < min_floor:
                min_floor = c
            if g == elev:
                items.append((idx, 0))
            if c == elev:
                items.append((idx, 1))

        # Generate candidate directions: avoid going down if all lower floors are empty
        dirs = []
        if elev < 3:
            dirs.append(elev + 1)
        if elev > min_floor:
            dirs.append(elev - 1)

        # Generate moves of 1 or 2 items
        num_items = len(items)
        moves = []
        for i in range(num_items):
            moves.append((items[i],))
            for j in range(i + 1, num_items):
                moves.append((items[i], items[j]))

        for next_elev in dirs:
            for move in moves:
                new_pairs = list(pairs)
                for idx, kind in move:
                    g, c = new_pairs[idx]
                    if kind == 0:
                        new_pairs[idx] = (next_elev, c)
                    else:
                        new_pairs[idx] = (g, next_elev)
                if not is_valid(new_pairs):
                    continue
                canonical = (next_elev, tuple(sorted(new_pairs)))
                if canonical == goal:
                    return steps + 1
                if canonical not in visited:
                    visited.add(canonical)
                    queue.append((canonical, steps + 1))

    raise RuntimeError("No solution found")


EXAMPLE = """The first floor contains a hydrogen-compatible microchip and a lithium-compatible microchip.
The second floor contains a hydrogen generator.
The third floor contains a lithium generator.
The fourth floor contains nothing relevant."""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 11, f"Expected 11, got {solve(EXAMPLE)}"
    data = get_data(day=11, year=2016)
    print(solve(data))
