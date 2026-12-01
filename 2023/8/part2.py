import itertools
import math
import re
from aocd import get_data

EXAMPLE = """LR

11A = (11B, XXX)
11B = (XXX, 11Z)
11Z = (11B, XXX)
22A = (22B, XXX)
22B = (22C, 22C)
22C = (22Z, 22Z)
22Z = (22B, 22B)
XXX = (XXX, XXX)
"""


def parse(data: str):
    lines = data.strip().splitlines()
    instructions = lines[0].strip()
    network = {}
    for line in lines[2:]:
        node, left, right = re.findall(r"[A-Z0-9]+", line)
        network[node] = (left, right)
    return instructions, network


def analyze_path(start: str, instructions: str, network: dict[str, tuple[str, str]]):
    n = len(instructions)
    seen: dict[tuple[str, int], int] = {}
    z_steps: list[int] = []
    cur = start
    step = 0
    while True:
        state = (cur, step % n)
        if state in seen:
            cycle_start = seen[state]
            cycle_len = step - cycle_start
            return cycle_start, cycle_len, z_steps
        seen[state] = step
        if cur.endswith("Z"):
            z_steps.append(step)
        left, right = network[cur]
        cur = left if instructions[step % n] == "L" else right
        step += 1


def combine_congruences(r1: int, m1: int, r2: int, m2: int):
    g = math.gcd(m1, m2)
    if (r2 - r1) % g != 0:
        return None
    lcm = m1 // g * m2
    # r1 + m1 * k ≡ r2 (mod m2) => (m1/g) * k ≡ (r2 - r1)/g (mod m2/g)
    m1_g = m1 // g
    m2_g = m2 // g
    diff_g = (r2 - r1) // g
    k = (diff_g * pow(m1_g, -1, m2_g)) % m2_g
    r = (r1 + m1 * k) % lcm
    return r, lcm


def solve(data: str) -> int:
    instructions, network = parse(data)
    starts = [node for node in network if node.endswith("A")]
    analyses = [analyze_path(s, instructions, network) for s in starts]

    # Check if any step < max_cycle_start works for all paths
    max_cycle_start = max(cs for cs, _, _ in analyses)
    for t in range(1, max_cycle_start):
        ok = True
        for cs, cl, zs in analyses:
            if t < cs:
                if t not in zs:
                    ok = False
                    break
            else:
                if not any(z >= cs and (t - z) % cl == 0 for z in zs):
                    ok = False
                    break
        if ok:
            return t

    # Otherwise, solve via generalized CRT over all cyclic z_steps
    cyclic_options = [
        [(z, cl) for z in zs if z >= cs]
        for cs, cl, zs in analyses
    ]
    best = None
    for combo in itertools.product(*cyclic_options):
        r, m = 0, 1
        valid = True
        min_t = max(max_cycle_start, 1)
        for z, cl in combo:
            min_t = max(min_t, z)
            res = combine_congruences(r, m, z % cl, cl)
            if res is None:
                valid = False
                break
            r, m = res
        if valid:
            # Smallest t >= min_t with t ≡ r (mod m)
            if r >= min_t:
                t = r
            else:
                k = (min_t - r + m - 1) // m
                t = r + k * m
            if best is None or t < best:
                best = t
    assert best is not None
    return best


if __name__ == "__main__":
    assert solve(EXAMPLE) == 6
    data = get_data(day=8, year=2023)
    print(solve(data))
