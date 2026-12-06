from fractions import Fraction
from aocd import get_data

from part1 import parse_graph, unfold_grid


def solve_affine_3pts(
    src: list[tuple[int, int]], dst: list[tuple[int, int]]
) -> tuple[tuple[Fraction, Fraction, Fraction], tuple[Fraction, Fraction, Fraction]]:
    """Solve exact 2D affine map (r, c) -> (x, y) from 3 non-collinear point pairs."""
    (r0, c0), (r1, c1), (r2, c2) = src
    dr1, dc1 = r1 - r0, c1 - c0
    dr2, dc2 = r2 - r0, c2 - c0
    det = dr1 * dc2 - dr2 * dc1
    assert det != 0, "Reference points must be non-collinear"

    def solve_coord(vals: tuple[int, int, int]) -> tuple[Fraction, Fraction, Fraction]:
        v0, v1, v2 = vals
        dv1, dv2 = v1 - v0, v2 - v0
        a = Fraction(dv1 * dc2 - dv2 * dc1, det)
        b = Fraction(dr1 * dv2 - dr2 * dv1, det)
        t = v0 - a * r0 - b * c0
        return a, b, t

    x_eq = solve_coord((dst[0][0], dst[1][0], dst[2][0]))
    y_eq = solve_coord((dst[0][1], dst[1][1], dst[2][1]))
    return x_eq, y_eq


def solve(
    text: str,
    anchors: dict[str, tuple[int, int]],
    target_id: str,
) -> str:
    adj = parse_graph(text)
    grid = unfold_grid(adj)
    pos = {cell: (r, c) for r, row in enumerate(grid) for c, cell in enumerate(row)}

    anchor_ids = list(anchors.keys())
    src = [pos[k] for k in anchor_ids]
    dst = [anchors[k] for k in anchor_ids]
    (ax, bx, tx), (ay, by, ty) = solve_affine_3pts(src, dst)

    # Verify rigid grid isometry (orthogonal 2x2 matrix with unit edge lengths)
    assert ax * ax + ay * ay == 1
    assert bx * bx + by * by == 1
    assert ax * bx + ay * by == 0

    r, c = pos[target_id]
    x = ax * r + bx * c + tx
    y = ay * r + by * c + ty
    assert x.denominator == 1 and y.denominator == 1
    return f"{x.numerator},{y.numerator}"


EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, {"1": (11, 20), "2": (10, 22), "3": (12, 20)}, "7") == "12,22"
    data = get_data(day=6, year=2026)
    print(solve(data, {"1": (47, 30), "2": (29, 59), "3": (56, 35)}, "2026"))
