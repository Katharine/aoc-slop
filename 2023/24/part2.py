from fractions import Fraction

from aocd import get_data


def parse(data: str) -> list[tuple[int, int, int, int, int, int]]:
    stones = []
    for line in data.strip().splitlines():
        pos, vel = line.split("@")
        px, py, pz = (int(v.strip()) for v in pos.split(","))
        vx, vy, vz = (int(v.strip()) for v in vel.split(","))
        stones.append((px, py, pz, vx, vy, vz))
    return stones


def cross(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def pair_equations(
    s1: tuple[int, int, int, int, int, int],
    s2: tuple[int, int, int, int, int, int],
) -> list[list[Fraction]]:
    p1, v1 = s1[:3], s1[3:]
    p2, v2 = s2[:3], s2[3:]
    # P x (v1 - v2) + (p1 - p2) x V = p1 x v1 - p2 x v2
    ax, ay, az = v1[0] - v2[0], v1[1] - v2[1], v1[2] - v2[2]
    bx, by, bz = p1[0] - p2[0], p1[1] - p2[1], p1[2] - p2[2]
    c1 = cross(p1, v1)
    c2 = cross(p2, v2)
    rx, ry, rz = c1[0] - c2[0], c1[1] - c2[1], c1[2] - c2[2]

    # Variables: [X, Y, Z, VX, VY, VZ, RHS]
    return [
        [Fraction(0), Fraction(az), Fraction(-ay), Fraction(0), Fraction(-bz), Fraction(by), Fraction(rx)],
        [Fraction(-az), Fraction(0), Fraction(ax), Fraction(bz), Fraction(0), Fraction(-bx), Fraction(ry)],
        [Fraction(ay), Fraction(-ax), Fraction(0), Fraction(-by), Fraction(bx), Fraction(0), Fraction(rz)],
    ]


def solve_linear_system(rows: list[list[Fraction]]) -> list[Fraction] | None:
    m = [row[:] for row in rows]
    n = 6
    pivot_row = 0
    for col in range(n):
        found = None
        for r in range(pivot_row, len(m)):
            if m[r][col] != 0:
                found = r
                break
        if found is None:
            return None
        m[pivot_row], m[found] = m[found], m[pivot_row]
        pv = m[pivot_row][col]
        m[pivot_row] = [x / pv for x in m[pivot_row]]
        for r in range(len(m)):
            if r != pivot_row and m[r][col] != 0:
                factor = m[r][col]
                m[r] = [m[r][c] - factor * m[pivot_row][c] for c in range(n + 1)]
        pivot_row += 1
    return [m[i][n] for i in range(n)]


def verify(stones: list[tuple[int, int, int, int, int, int]], sol: tuple[int, int, int, int, int, int]) -> None:
    X, Y, Z, VX, VY, VZ = sol
    for px, py, pz, vx, vy, vz in stones:
        t = None
        for p, v, P, V in ((px, vx, X, VX), (py, vy, Y, VY), (pz, vz, Z, VZ)):
            if v != V:
                assert (P - p) % (v - V) == 0, "Non-integer collision time"
                ti = (P - p) // (v - V)
                if t is None:
                    t = ti
                else:
                    assert ti == t, "Mismatched collision time across axes"
            else:
                assert P == p, "Parallel without collision"
        assert t is not None and t >= 0, f"Invalid collision time {t}"


def solve(data: str) -> int:
    stones = parse(data)
    eqs: list[list[Fraction]] = []
    sol_frac = None
    for k in range(1, len(stones)):
        eqs.extend(pair_equations(stones[0], stones[k]))
        if len(eqs) >= 6:
            sol_frac = solve_linear_system(eqs)
            if sol_frac is not None:
                break
    assert sol_frac is not None, "Could not find unique linear solution"
    assert all(x.denominator == 1 for x in sol_frac), f"Non-integer solution: {sol_frac}"
    sol = tuple(x.numerator for x in sol_frac)
    verify(stones, sol)
    return sol[0] + sol[1] + sol[2]


EXAMPLE = """\
19, 13, 30 @ -2,  1, -2
18, 19, 22 @ -1, -1, -2
20, 25, 34 @ -2, -2, -4
12, 31, 28 @ -1, -2, -1
20, 19, 15 @  1, -5, -3
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 47
    data = get_data(day=24, year=2023)
    print(solve(data))
