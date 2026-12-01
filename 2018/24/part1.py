from dataclasses import dataclass, field
import re
from aocd import get_data

LINE_RE = re.compile(
    r"(\d+) units each with (\d+) hit points "
    r"(?:\(([^)]+)\) )?"
    r"with an attack that does (\d+) (\w+) damage at initiative (\d+)"
)


@dataclass
class Group:
    army: str
    group_id: int
    units: int
    hp: int
    attack_damage: int
    attack_type: str
    initiative: int
    weak: set[str] = field(default_factory=set)
    immune: set[str] = field(default_factory=set)

    @property
    def effective_power(self) -> int:
        return self.units * self.attack_damage

    def damage_to(self, other: "Group") -> int:
        if self.attack_type in other.immune:
            return 0
        mult = 2 if self.attack_type in other.weak else 1
        return self.effective_power * mult


def parse(data: str) -> list[Group]:
    groups: list[Group] = []
    army = ""
    gid = 0
    for line in data.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.endswith(":"):
            army = line[:-1]
            gid = 0
            continue
        m = LINE_RE.fullmatch(line)
        if not m:
            raise ValueError(f"Cannot parse line: {line}")
        gid += 1
        units, hp, mods, dmg, atk_type, init = m.groups()
        weak: set[str] = set()
        immune: set[str] = set()
        if mods:
            for part in mods.split("; "):
                if part.startswith("weak to "):
                    weak.update(part[len("weak to ") :].split(", "))
                elif part.startswith("immune to "):
                    immune.update(part[len("immune to ") :].split(", "))
                else:
                    raise ValueError(f"Unknown modifier: {part}")
        groups.append(
            Group(
                army=army,
                group_id=gid,
                units=int(units),
                hp=int(hp),
                attack_damage=int(dmg),
                attack_type=atk_type,
                initiative=int(init),
                weak=weak,
                immune=immune,
            )
        )
    return groups


def simulate(groups: list[Group]) -> tuple[str | None, int]:
    while True:
        armies = {g.army for g in groups if g.units > 0}
        if len(armies) <= 1:
            winner = next(iter(armies)) if armies else None
            return winner, sum(g.units for g in groups if g.units > 0)

        alive = [g for g in groups if g.units > 0]

        # Target selection phase
        alive.sort(key=lambda g: (g.effective_power, g.initiative), reverse=True)
        targets: dict[int, Group] = {}
        targeted: set[int] = set()

        for attacker in alive:
            candidates = [
                d
                for d in alive
                if d.army != attacker.army
                and id(d) not in targeted
                and attacker.damage_to(d) > 0
            ]
            if not candidates:
                continue
            target = max(
                candidates,
                key=lambda d: (attacker.damage_to(d), d.effective_power, d.initiative),
            )
            targets[id(attacker)] = target
            targeted.add(id(target))

        # Attacking phase
        alive.sort(key=lambda g: g.initiative, reverse=True)
        total_killed = 0
        for attacker in alive:
            if attacker.units <= 0:
                continue
            target = targets.get(id(attacker))
            if target is None or target.units <= 0:
                continue
            dmg = attacker.damage_to(target)
            killed = min(target.units, dmg // target.hp)
            target.units -= killed
            total_killed += killed

        if total_killed == 0:
            return None, sum(g.units for g in groups if g.units > 0)


def solve(data: str) -> int:
    groups = parse(data)
    _, remaining = simulate(groups)
    return remaining


EXAMPLE = """\
Immune System:
17 units each with 5390 hit points (weak to radiation, bludgeoning) with an attack that does 4507 fire damage at initiative 2
989 units each with 1274 hit points (immune to fire; weak to bludgeoning, slashing) with an attack that does 25 slashing damage at initiative 3

Infection:
801 units each with 4706 hit points (weak to radiation) with an attack that does 116 bludgeoning damage at initiative 1
4485 units each with 2961 hit points (immune to radiation; weak to fire, cold) with an attack that does 12 slashing damage at initiative 4
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 5216, f"Expected 5216, got {solve(EXAMPLE)}"
    data = get_data(day=24, year=2018)
    print(solve(data))
