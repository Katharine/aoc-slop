import heapq
import re
from aocd import get_data


def parse_input(text: str, extra_floor0_pairs: int = 0) -> tuple[int, tuple[tuple[int, int], ...]]:
    gens: dict[str, int] = {}
    chips: dict[str, int] = {}
    for floor, line in enumerate(text.strip().splitlines()):
        for elem in re.findall(r"(\w+) generator", line):
            gens[elem] = floor
        for elem in re.findall(r"(\w+)-compatible microchip", line):
            chips[elem] = floor
    assert set(gens.keys()) == set(chips.keys()), (gens, chips)
    pairs = [(gens[e], chips[e]) for e in gens]
    pairs.extend([(0, 0)] * extra_floor0_pairs)
    return 0, tuple(sorted(pairs))


def is_valid(pairs: list[tuple[int, int]]) -> bool:
    gen_floors = 0
    for g, _ in pairs:
        gen_floors |= 1 << g
    for g, c in pairs:
        if g != c and (gen_floors & (1 << c)):
            return False
    return True


def heuristic(pairs: tuple[tuple[int, int], ...]) -> int:
    dist = 0
    for g, c in pairs:
        dist += (3 - g) + (3 - c)
    return (dist + 1) // 2


def solve(text: str, extra_floor0_pairs: int = 2) -> int:
    start_state = parse_input(text, extra_floor0_pairs=extra_floor0_pairs)
    n = len(start_state[1])
    goal = (3, ((3, 3),) * n)
    if start_state == goal:
        return 0

    g_score: dict[tuple[int, tuple[tuple[int, int], ...]], int] = {start_state: 0}
    heap = [(heuristic(start_state[1]), 0, start_state)]

    while heap:
        _, steps, state = heapq.heappop(heap)
        if state == goal:
            return steps
        if steps > g_score[state]:
            continue

        elev, pairs = state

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

        dirs = []
        if elev < 3:
            dirs.append(elev + 1)
        if elev > min_floor:
            dirs.append(elev - 1)

        num_items = len(items)
        moves = []
        for i in range(num_items):
            moves.append((items[i],))
            for j in range(i + 1, num_items):
                moves.append((items[i], items[j]))

        next_steps = steps + 1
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
                prev = g_score.get(canonical)
                if prev is None or next_steps < prev:
                    g_score[canonical] = next_steps
                    heapq.heappush(heap, (next_steps + heuristic(canonical[1]), next_steps, canonical))

    raise RuntimeError("No solution found")


EXAMPLE = """The first floor contains a hydrogen-compatible microchip and a lithium-compatible microchip.
The second floor contains a hydrogen generator.
The third floor contains a lithium generator.
The fourth floor contains nothing relevant."""

if __name__ == "__main__":
    assert solve(EXAMPLE, extra_floor0_pairs=0) == 11
    data = get_data(day=11, year=2016)
    assert solve(data, extra_floor0_pairs=0) == 31
    print(solve(data, extra_floor0_pairs=2))
