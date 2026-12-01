import math
import re
from aocd import get_data


def parse(text: str) -> list[tuple[int, ...]]:
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().splitlines()]


def max_geodes(bp: tuple[int, ...], total_time: int) -> int:
    _, oo, co, obo, obc, go, gob = bp
    max_o = max(oo, co, obo, go)
    best = 0

    def dfs(t: int, o: int, c: int, ob: int, ro: int, rc: int, rob: int, g: int) -> None:
        nonlocal best
        if g > best:
            best = g
        if t <= 1:
            return
        if g + (t - 1) * t // 2 <= best:
            return

        # Geode robot
        if rob > 0:
            wo = 0 if o >= go else (go - o + ro - 1) // ro
            wob = 0 if ob >= gob else (gob - ob + rob - 1) // rob
            dt = (wo if wo > wob else wob) + 1
            if t - dt >= 1:
                dfs(
                    t - dt,
                    o + ro * dt - go,
                    c + rc * dt,
                    ob + rob * dt - gob,
                    ro,
                    rc,
                    rob,
                    g + (t - dt),
                )

        # Obsidian robot
        if rc > 0 and rob < gob:
            wo = 0 if o >= obo else (obo - o + ro - 1) // ro
            wc = 0 if c >= obc else (obc - c + rc - 1) // rc
            dt = (wo if wo > wc else wc) + 1
            if t - dt >= 3:
                dfs(
                    t - dt,
                    o + ro * dt - obo,
                    c + rc * dt - obc,
                    ob + rob * dt,
                    ro,
                    rc,
                    rob + 1,
                    g,
                )

        # Clay robot
        if rc < obc:
            wo = 0 if o >= co else (co - o + ro - 1) // ro
            dt = wo + 1
            if t - dt >= 5:
                dfs(
                    t - dt,
                    o + ro * dt - co,
                    c + rc * dt,
                    ob + rob * dt,
                    ro,
                    rc + 1,
                    rob,
                    g,
                )

        # Ore robot
        if ro < max_o:
            wo = 0 if o >= oo else (oo - o + ro - 1) // ro
            dt = wo + 1
            if t - dt >= 3:
                dfs(
                    t - dt,
                    o + ro * dt - oo,
                    c + rc * dt,
                    ob + rob * dt,
                    ro + 1,
                    rc,
                    rob,
                    g,
                )

    dfs(total_time, 0, 0, 0, 1, 0, 0, 0)
    return best


def solve(data: str) -> int:
    return math.prod(max_geodes(bp, 32) for bp in parse(data)[:3])


if __name__ == "__main__":
    print(solve(get_data(day=19, year=2022)))
