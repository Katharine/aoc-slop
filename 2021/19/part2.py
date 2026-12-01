from collections import Counter, deque
from itertools import combinations, permutations, product
from aocd import get_data


def get_rotations():
    """Return all 24 proper 3D rotation matrices (det == +1)."""
    rots = []
    for perm in permutations((0, 1, 2)):
        for signs in product((-1, 1), repeat=3):
            m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
            for r in range(3):
                m[r][perm[r]] = signs[r]
            det = (
                m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
            )
            if det == 1:
                rots.append(tuple(tuple(row) for row in m))
    assert len(rots) == 24
    return rots


ROTATIONS = get_rotations()


def apply_rot(pt, rot):
    x, y, z = pt
    return (
        rot[0][0] * x + rot[0][1] * y + rot[0][2] * z,
        rot[1][0] * x + rot[1][1] * y + rot[1][2] * z,
        rot[2][0] * x + rot[2][1] * y + rot[2][2] * z,
    )


def parse_input(data: str):
    scanners = []
    for block in data.strip().split("\n\n"):
        lines = block.strip().splitlines()
        pts = []
        for line in lines[1:]:
            x, y, z = map(int, line.split(","))
            pts.append((x, y, z))
        scanners.append(pts)
    return scanners


def pair_signatures(pts):
    sigs = Counter()
    n = len(pts)
    for i in range(n):
        x1, y1, z1 = pts[i]
        for j in range(i + 1, n):
            x2, y2, z2 = pts[j]
            sig = tuple(sorted((abs(x1 - x2), abs(y1 - y2), abs(z1 - z2))))
            sigs[sig] += 1
    return sigs


def try_align(aligned_pts, unaligned_pts):
    for rot in ROTATIONS:
        rotated = [apply_rot(p, rot) for p in unaligned_pts]
        counts = Counter()
        for ax, ay, az in aligned_pts:
            for bx, by, bz in rotated:
                offset = (ax - bx, ay - by, az - bz)
                counts[offset] += 1
        offset, best = counts.most_common(1)[0]
        if best >= 12:
            ox, oy, oz = offset
            transformed = [(bx + ox, by + oy, bz + oz) for bx, by, bz in rotated]
            return offset, transformed
    return None


def align_all(scanners):
    n = len(scanners)
    sigs = [pair_signatures(pts) for pts in scanners]
    aligned = {0: scanners[0]}
    positions = {0: (0, 0, 0)}
    remaining = set(range(1, n))
    queue = deque([0])

    while queue:
        curr = queue.popleft()
        curr_pts = aligned[curr]
        curr_sig = sigs[curr]
        found = []
        for other in remaining:
            common_pairs = sum((curr_sig & sigs[other]).values())
            if common_pairs < 66:
                continue
            res = try_align(curr_pts, scanners[other])
            if res is not None:
                pos, transformed = res
                positions[other] = pos
                aligned[other] = transformed
                found.append(other)
        for other in found:
            remaining.remove(other)
            queue.append(other)

    assert not remaining, f"Unaligned scanners remain: {remaining}"
    all_beacons = set()
    for pts in aligned.values():
        all_beacons.update(pts)
    return positions, all_beacons


def solve(data: str) -> int:
    scanners = parse_input(data)
    positions, _ = align_all(scanners)
    return max(
        abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])
        for a, b in combinations(positions.values(), 2)
    )


if __name__ == "__main__":
    data = get_data(day=19, year=2021)
    print(solve(data))
