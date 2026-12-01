from collections import defaultdict
from math import isqrt
import re
from aocd import get_data

LINE_RE = re.compile(
    r"p=<\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)>,\s*"
    r"v=<\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)>,\s*"
    r"a=<\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)>"
)


def parse(text: str):
    particles = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = LINE_RE.match(line)
        if not m:
            raise ValueError(f"Cannot parse line: {line}")
        nums = [int(x) for x in m.groups()]
        particles.append((nums[0:3], nums[3:6], nums[6:9]))
    return particles


def solve_axis(dp: int, dv: int, da: int):
    """Return None if identical for all t >= 0, else a set of integer t >= 0."""
    A = da
    B = 2 * dv + da
    C = 2 * dp
    if A == 0:
        if B == 0:
            return None if C == 0 else set()
        if (-C) % B == 0:
            t = (-C) // B
            return {t} if t >= 0 else set()
        return set()
    disc = B * B - 4 * A * C
    if disc < 0:
        return set()
    r = isqrt(disc)
    if r * r != disc:
        return set()
    res = set()
    denom = 2 * A
    for num in (-B - r, -B + r):
        if num % denom == 0:
            t = num // denom
            if t >= 0:
                res.add(t)
    return res


def collision_times(p1, p2):
    """Return set of integer ticks t >= 0 where particles p1 and p2 collide."""
    times = None
    for c in range(3):
        axis_t = solve_axis(p1[0][c] - p2[0][c], p1[1][c] - p2[1][c], p1[2][c] - p2[2][c])
        if axis_t is None:
            continue
        if times is None:
            times = axis_t
        else:
            times &= axis_t
        if not times:
            return set()
    if times is None:
        return {0}
    return times


def solve(text: str) -> int:
    particles = parse(text)
    n = len(particles)
    events = defaultdict(list)
    for i in range(n):
        pi = particles[i]
        for j in range(i + 1, n):
            ts = collision_times(pi, particles[j])
            for t in ts:
                events[t].append((i, j))

    alive = set(range(n))
    for t in sorted(events):
        destroyed = set()
        for i, j in events[t]:
            if i in alive and j in alive:
                destroyed.add(i)
                destroyed.add(j)
        alive -= destroyed
    return len(alive)


def simulate(text: str, ticks: int) -> int:
    particles = [[list(p), list(v), list(a)] for p, v, a in parse(text)]
    # Check t=0 collisions
    pos_map = defaultdict(list)
    for idx, (p, _, _) in enumerate(particles):
        pos_map[tuple(p)].append(idx)
    particles = [particles[idxs[0]] for idxs in pos_map.values() if len(idxs) == 1]

    for _ in range(ticks):
        pos_map = defaultdict(list)
        for idx, (p, v, a) in enumerate(particles):
            v[0] += a[0]
            v[1] += a[1]
            v[2] += a[2]
            p[0] += v[0]
            p[1] += v[1]
            p[2] += v[2]
            pos_map[(p[0], p[1], p[2])].append(idx)
        particles = [particles[idxs[0]] for idxs in pos_map.values() if len(idxs) == 1]
    return len(particles)


if __name__ == "__main__":
    example = """p=<-6,0,0>, v=< 3,0,0>, a=< 0,0,0>
p=<-4,0,0>, v=< 2,0,0>, a=< 0,0,0>
p=<-2,0,0>, v=< 1,0,0>, a=< 0,0,0>
p=< 3,0,0>, v=<-1,0,0>, a=< 0,0,0>"""
    assert solve(example) == 1
    assert simulate(example, 10) == 1

    data = get_data(day=20, year=2017)
    ans = solve(data)
    ans_sim = simulate(data, 1000)
    assert ans == ans_sim, (ans, ans_sim)
    print(ans)
