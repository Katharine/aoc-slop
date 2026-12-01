import heapq
from functools import cache
from aocd import get_data

NUM_PAD = {
    (0, 0): "7", (0, 1): "8", (0, 2): "9",
    (1, 0): "4", (1, 1): "5", (1, 2): "6",
    (2, 0): "1", (2, 1): "2", (2, 2): "3",
                 (3, 1): "0", (3, 2): "A",
}

DIR_PAD = {
                 (0, 1): "^", (0, 2): "A",
    (1, 0): "<", (1, 1): "v", (1, 2): ">",
}

NUM_POS = {v: k for k, v in NUM_PAD.items()}
DIR_POS = {v: k for k, v in DIR_PAD.items()}

DIRS = {
    "^": (-1, 0),
    "v": (1, 0),
    "<": (0, -1),
    ">": (0, 1),
}


def shortest_press_cost(pad, pos_map, src, dst, child_cost_fn):
    start_rc = pos_map[src]
    target_rc = pos_map[dst]
    # State: (cost, r, c, controller_key)
    pq = [(0, start_rc[0], start_rc[1], "A")]
    best = {(start_rc[0], start_rc[1], "A"): 0}
    ans = float("inf")

    while pq:
        cost, r, c, ctrl = heapq.heappop(pq)
        if cost >= ans:
            continue
        if cost > best.get((r, c, ctrl), float("inf")):
            continue
        if (r, c) == target_rc:
            total = cost + child_cost_fn(ctrl, "A")
            if total < ans:
                ans = total
        for d, (dr, dc) in DIRS.items():
            nr, nc = r + dr, c + dc
            if (nr, nc) in pad:
                ncost = cost + child_cost_fn(ctrl, d)
                state = (nr, nc, d)
                if ncost < best.get(state, float("inf")):
                    best[state] = ncost
                    heapq.heappush(pq, (ncost, nr, nc, d))
    return ans


@cache
def dir_cost(src, dst, depth):
    if depth == 0:
        return 1
    return shortest_press_cost(
        DIR_PAD, DIR_POS, src, dst, lambda a, b: dir_cost(a, b, depth - 1)
    )


def code_length(code, num_dir_robots):
    total = 0
    cur = "A"
    for ch in code:
        total += shortest_press_cost(
            NUM_PAD, NUM_POS, cur, ch, lambda a, b: dir_cost(a, b, num_dir_robots)
        )
        cur = ch
    return total


def solve(data, num_dir_robots=2):
    total = 0
    for line in data.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        length = code_length(line, num_dir_robots)
        num_val = int(line[:-1])
        total += length * num_val
    return total


if __name__ == "__main__":
    data = get_data(day=21, year=2024)
    print(solve(data, num_dir_robots=2))
