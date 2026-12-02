from __future__ import annotations

from aocd import get_data


def parse(data: str) -> tuple[list[list[str]], list[tuple[int, int, list[int]]]]:
    blocks = data.strip().split("\n\n")
    shapes_by_idx: dict[int, list[str]] = {}
    for block in blocks[:-1]:
        lines = block.splitlines()
        idx = int(lines[0].rstrip(":"))
        shapes_by_idx[idx] = lines[1:]
    shapes = [shapes_by_idx[i] for i in range(len(shapes_by_idx))]

    regions: list[tuple[int, int, list[int]]] = []
    for line in blocks[-1].splitlines():
        dims, rest = line.split(": ")
        w, h = map(int, dims.split("x"))
        counts = list(map(int, rest.split()))
        regions.append((w, h, counts))
    return shapes, regions


def shape_orientations(grid: list[str]) -> list[tuple[int, int, tuple[tuple[int, int], ...]]]:
    cells = [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "#"
    ]
    seen: set[tuple[tuple[int, int], ...]] = set()
    result: list[tuple[int, int, tuple[tuple[int, int], ...]]] = []

    pts = cells
    for _ in range(2):
        for _ in range(4):
            min_r = min(r for r, _ in pts)
            min_c = min(c for _, c in pts)
            norm = tuple(sorted((r - min_r, c - min_c) for r, c in pts))
            if norm not in seen:
                seen.add(norm)
                sh = max(r for r, _ in norm) + 1
                sw = max(c for _, c in norm) + 1
                result.append((sh, sw, norm))
            pts = [(c, -r) for r, c in pts]
        pts = [(r, -c) for r, c in pts]
    return result


def can_fit(
    w: int,
    h: int,
    counts: list[int],
    shapes: list[list[str]],
    orientations: list[list[tuple[int, int, tuple[tuple[int, int], ...]]]],
    areas: list[int],
    box_h: int,
    box_w: int,
) -> bool:
    total_area = sum(c * a for c, a in zip(counts, areas))
    if total_area > w * h:
        return False

    total_pieces = sum(counts)
    if total_pieces <= (h // box_h) * (w // box_w) or total_pieces <= (h // box_w) * (w // box_h):
        return True

    # General exact solver for tight/ambiguous regions (e.g., examples):
    # Precompute bitmask placements for each shape type.
    placements: list[list[int]] = []
    for orients in orientations:
        masks: list[int] = []
        for sh, sw, cells in orients:
            if sh > h or sw > w:
                continue
            for r0 in range(h - sh + 1):
                for c0 in range(w - sw + 1):
                    m = 0
                    for dr, dc in cells:
                        m |= 1 << ((r0 + dr) * w + (c0 + dc))
                    masks.append(m)
        masks.sort()
        placements.append(masks)

    # Order pieces by largest area first, then fewest placements; enforce
    # non-decreasing placement index among identical pieces to break symmetry.
    piece_types = sorted(
        (i for i, c in enumerate(counts) if c > 0),
        key=lambda i: (-areas[i], len(placements[i])),
    )
    pieces: list[int] = []
    for i in piece_types:
        pieces.extend([i] * counts[i])

    # Precompute suffix required areas and masks covering each cell for quick pruning
    n = len(pieces)

    def dfs(idx: int, used: int, min_pos: int) -> bool:
        if idx == n:
            return True
        ptype = pieces[idx]
        p_masks = placements[ptype]
        next_same = idx + 1 < n and pieces[idx + 1] == ptype
        start = min_pos if (idx > 0 and pieces[idx - 1] == ptype) else 0
        for pos in range(start, len(p_masks)):
            m = p_masks[pos]
            if not (used & m):
                if dfs(idx + 1, used | m, pos + 1 if next_same else 0):
                    return True
        return False

    return dfs(0, 0, 0)


def solve(data: str) -> int:
    shapes, regions = parse(data)
    orientations = [shape_orientations(g) for g in shapes]
    areas = [sum(row.count("#") for row in g) for g in shapes]
    box_h = max(len(g) for g in shapes)
    box_w = max(len(g[0]) for g in shapes)

    ans = 0
    for w, h, counts in regions:
        if can_fit(w, h, counts, shapes, orientations, areas, box_h, box_w):
            ans += 1
    return ans


EXAMPLE = """\
0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2
"""


if __name__ == "__main__":
    ex = solve(EXAMPLE)
    assert ex == 2, f"Expected 2 on example, got {ex}"
    data = get_data(day=12, year=2025)
    print(solve(data))
