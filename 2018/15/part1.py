from collections import deque
from dataclasses import dataclass


DIRS = ((-1, 0), (0, -1), (0, 1), (1, 0))


@dataclass
class Unit:
    kind: str
    r: int
    c: int
    hp: int = 200
    ap: int = 3
    alive: bool = True


def parse(data: str, elf_ap: int = 3):
    lines = data.splitlines()
    walls = set()
    units: list[Unit] = []
    occupied: dict[tuple[int, int], Unit] = {}
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#":
                walls.add((r, c))
            elif ch in ("E", "G"):
                ap = elf_ap if ch == "E" else 3
                u = Unit(ch, r, c, 200, ap, True)
                units.append(u)
                occupied[(r, c)] = u
    return walls, units, occupied


def choose_step(
    unit: Unit,
    in_range: set[tuple[int, int]],
    walls: set[tuple[int, int]],
    occupied: dict[tuple[int, int], Unit],
) -> tuple[int, int] | None:
    visited = {(unit.r, unit.c)}
    queue: deque[tuple[int, int, tuple[int, int]]] = deque()
    for dr, dc in DIRS:
        nr, nc = unit.r + dr, unit.c + dc
        pos = (nr, nc)
        if pos not in walls and pos not in occupied:
            if pos in in_range:
                return pos
            visited.add(pos)
            queue.append((nr, nc, pos))

    while queue:
        found: list[tuple[tuple[int, int], tuple[int, int]]] = []
        for _ in range(len(queue)):
            r, c, first_step = queue.popleft()
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                pos = (nr, nc)
                if pos in visited or pos in walls or pos in occupied:
                    continue
                visited.add(pos)
                if pos in in_range:
                    found.append((pos, first_step))
                else:
                    queue.append((nr, nc, first_step))
        if found:
            # Nearest in-range square first in reading order; first_step is already
            # minimal in reading order because BFS expands in reading order of first_step.
            found.sort(key=lambda item: item[0])
            return found[0][1]
    return None


def simulate(data: str, elf_ap: int = 3, stop_on_elf_death: bool = False):
    walls, units, occupied = parse(data, elf_ap=elf_ap)
    rounds = 0

    while True:
        units = [u for u in units if u.alive]
        units.sort(key=lambda u: (u.r, u.c))

        for unit in units:
            if not unit.alive:
                continue

            enemy_kind = "G" if unit.kind == "E" else "E"
            targets = [u for u in units if u.alive and u.kind == enemy_kind]
            if not targets:
                total_hp = sum(u.hp for u in units if u.alive)
                winner = unit.kind
                return rounds, total_hp, rounds * total_hp, winner

            # Check if already adjacent to a target
            adj_enemies = [
                occupied[(unit.r + dr, unit.c + dc)]
                for dr, dc in DIRS
                if (unit.r + dr, unit.c + dc) in occupied
                and occupied[(unit.r + dr, unit.c + dc)].kind == enemy_kind
            ]

            if not adj_enemies:
                in_range = set()
                for t in targets:
                    for dr, dc in DIRS:
                        pos = (t.r + dr, t.c + dc)
                        if pos not in walls and pos not in occupied:
                            in_range.add(pos)

                if in_range:
                    step = choose_step(unit, in_range, walls, occupied)
                    if step is not None:
                        del occupied[(unit.r, unit.c)]
                        unit.r, unit.c = step
                        occupied[step] = unit

                        adj_enemies = [
                            occupied[(unit.r + dr, unit.c + dc)]
                            for dr, dc in DIRS
                            if (unit.r + dr, unit.c + dc) in occupied
                            and occupied[(unit.r + dr, unit.c + dc)].kind == enemy_kind
                        ]

            if adj_enemies:
                adj_enemies.sort(key=lambda t: (t.hp, t.r, t.c))
                target = adj_enemies[0]
                target.hp -= unit.ap
                if target.hp <= 0:
                    target.alive = False
                    del occupied[(target.r, target.c)]
                    if stop_on_elf_death and target.kind == "E":
                        return None

        rounds += 1


def solve(data: str) -> int:
    _, _, outcome, _ = simulate(data)
    return outcome


if __name__ == "__main__":
    from aocd import get_data

    data = get_data(day=15, year=2018)
    print(solve(data))
