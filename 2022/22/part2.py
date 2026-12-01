import math
import re
from collections import deque
from aocd import get_data

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

Vec3 = tuple[int, int, int]


def neg(v: Vec3) -> Vec3:
    return (-v[0], -v[1], -v[2])


def add(a: Vec3, b: Vec3) -> Vec3:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def scale(s: int, v: Vec3) -> Vec3:
    return (s * v[0], s * v[1], s * v[2])


def dot(a: Vec3, b: Vec3) -> int:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def solve(data: str) -> int:
    map_part, path_part = data.split("\n\n")
    grid: dict[tuple[int, int], str] = {}
    for r, line in enumerate(map_part.splitlines()):
        for c, ch in enumerate(line):
            if ch in ".#":
                grid[(r, c)] = ch

    n_sq, rem = divmod(len(grid), 6)
    assert rem == 0
    N = math.isqrt(n_sq)
    assert 6 * N * N == len(grid)

    # Identify the 6 face positions in macro-grid coordinates (fr, fc)
    faces = sorted({(r // N, c // N) for (r, c) in grid})
    assert len(faces) == 6
    face_set = set(faces)

    # Fold net into 3D via BFS: each face gets an orthonormal frame (normal, right, down)
    start_face = faces[0]
    face_frames: dict[tuple[int, int], tuple[Vec3, Vec3, Vec3]] = {
        start_face: ((0, 0, 1), (1, 0, 0), (0, -1, 0))
    }
    q = deque([start_face])
    while q:
        fr, fc = q.popleft()
        normal, right, down = face_frames[(fr, fc)]
        neighbors = [
            ((fr, fc + 1), (right, neg(normal), down)),  # right
            ((fr + 1, fc), (down, right, neg(normal))),  # down
            ((fr, fc - 1), (neg(right), normal, down)),  # left
            ((fr - 1, fc), (neg(down), right, normal)),  # up
        ]
        for nf, nframe in neighbors:
            if nf in face_set:
                if nf not in face_frames:
                    face_frames[nf] = nframe
                    q.append(nf)
                else:
                    assert face_frames[nf] == nframe, "Inconsistent cube folding"

    assert len(face_frames) == 6
    normal_to_face: dict[Vec3, tuple[int, int]] = {
        frame[0]: face for face, frame in face_frames.items()
    }
    assert len(normal_to_face) == 6

    def step_cube(r: int, c: int, facing: int) -> tuple[int, int, int]:
        dr, dc = DIRS[facing]
        nr, nc = r + dr, c + dc
        if (nr, nc) in grid:
            return nr, nc, facing

        fr, fc = r // N, c // N
        lr, lc = r % N, c % N
        normal, right, down = face_frames[(fr, fc)]
        dir_vecs = [right, down, neg(right), neg(down)]
        dir3d = dir_vecs[facing]

        # 3D doubled integer coordinates of current tile center
        u = 2 * lc - (N - 1)
        v = 2 * lr - (N - 1)
        pos = add(add(scale(N, normal), scale(u, right)), scale(v, down))

        # Step around the cube edge onto the adjacent face
        new_pos = add(add(pos, dir3d), neg(normal))
        new_normal = dir3d
        new_dir3d = neg(normal)

        nfr, nfc = normal_to_face[new_normal]
        nn, nr_vec, nd_vec = face_frames[(nfr, nfc)]
        assert nn == new_normal
        assert dot(new_pos, nn) == N

        u2 = dot(new_pos, nr_vec)
        v2 = dot(new_pos, nd_vec)
        nlc = (u2 + (N - 1)) // 2
        nlr = (v2 + (N - 1)) // 2
        assert 0 <= nlr < N and 0 <= nlc < N

        new_dir_vecs = [nr_vec, nd_vec, neg(nr_vec), neg(nd_vec)]
        new_facing = new_dir_vecs.index(new_dir3d)
        return nfr * N + nlr, nfc * N + nlc, new_facing

    # Verify involution property on every boundary tile/facing
    for (r, c) in grid:
        for f in range(4):
            dr, dc = DIRS[f]
            if (r + dr, c + dc) not in grid:
                nr, nc, nf = step_cube(r, c, f)
                assert (nr, nc) in grid
                br, bc, bf = step_cube(nr, nc, (nf + 2) % 4)
                assert (br, bc, (bf + 2) % 4) == (r, c, f)

    # Start at leftmost open tile of row 0 (1-indexed row 1)
    r = 0
    c = min(col for (row, col), ch in grid.items() if row == 0 and ch == ".")
    facing = 0

    tokens = re.findall(r"\d+|[LR]", path_part.strip())
    for tok in tokens:
        if tok == "R":
            facing = (facing + 1) % 4
        elif tok == "L":
            facing = (facing - 1) % 4
        else:
            for _ in range(int(tok)):
                nr, nc, nf = step_cube(r, c, facing)
                if grid[(nr, nc)] == "#":
                    break
                r, c, facing = nr, nc, nf

    return 1000 * (r + 1) + 4 * (c + 1) + facing


if __name__ == "__main__":
    example = """        ...#
        .#..
        #...
        ....
...#.......#
........#...
..#....#....
..........#.
        ...#....
        .....#..
        .#......
        ......#.

10R5L5R10L4R5L5"""
    assert solve(example) == 5031, f"Expected 5031, got {solve(example)}"

    data = get_data(day=22, year=2022)
    print(solve(data))
