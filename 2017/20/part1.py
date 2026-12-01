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


def asymptotic_key(particle):
    p, v, a = particle
    A = 0
    B = 0
    C = 0
    for pc, vc, ac in zip(p, v, a):
        if ac != 0:
            s = 1 if ac > 0 else -1
        elif vc != 0:
            s = 1 if vc > 0 else -1
        elif pc != 0:
            s = 1 if pc > 0 else -1
        else:
            s = 0
        A += abs(ac)
        B += s * (2 * vc + ac)
        C += 2 * s * pc
    return (A, B, C)


def solve(text: str) -> int:
    particles = parse(text)
    return min(range(len(particles)), key=lambda i: asymptotic_key(particles[i]))


if __name__ == "__main__":
    example = """p=< 3,0,0>, v=< 2,0,0>, a=<-1,0,0>
p=< 4,0,0>, v=< 0,0,0>, a=<-2,0,0>"""
    assert solve(example) == 0

    data = get_data(day=20, year=2017)
    ans = solve(data)

    # Cross-check with direct evaluation at large t
    particles = parse(data)
    t = 10**12
    def dist_at(part):
        p, v, a = part
        return sum(abs(pc + vc * t + ac * t * (t + 1) // 2) for pc, vc, ac in zip(p, v, a))
    ans_check = min(range(len(particles)), key=lambda i: dist_at(particles[i]))
    assert ans == ans_check, (ans, ans_check)
    # Check uniqueness
    keys = sorted((asymptotic_key(part), i) for i, part in enumerate(particles))
    assert keys[0][0] != keys[1][0], f"Tie found: {keys[:5]}"
    print(ans)
