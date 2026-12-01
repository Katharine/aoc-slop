from functools import lru_cache
from aocd import get_data


def parse(text: str) -> dict[str, list[str]]:
    graph: dict[str, list[str]] = {}
    for line in text.strip().splitlines():
        src, dsts = line.split(":")
        graph[src.strip()] = dsts.split()
    return graph


def solve(text: str) -> int:
    graph = parse(text)

    # Verify the subgraph reachable from "svr" is a DAG
    state: dict[str, int] = {}

    def check_dag(node: str) -> None:
        state[node] = 1
        for nxt in graph.get(node, ()):
            s = state.get(nxt, 0)
            if s == 1:
                raise ValueError(f"Cycle detected involving {node} -> {nxt}")
            if s == 0:
                check_dag(nxt)
        state[node] = 2

    check_dag("svr")

    @lru_cache(maxsize=None)
    def count_paths(node: str, seen_dac: bool, seen_fft: bool) -> int:
        if node == "dac":
            seen_dac = True
        elif node == "fft":
            seen_fft = True
        if node == "out":
            return 1 if (seen_dac and seen_fft) else 0
        return sum(
            count_paths(nxt, seen_dac, seen_fft) for nxt in graph.get(node, ())
        )

    ans = count_paths("svr", False, False)

    # Cross-check with DAG segment decomposition
    @lru_cache(maxsize=None)
    def ways(src: str, dst: str) -> int:
        if src == dst:
            return 1
        return sum(ways(nxt, dst) for nxt in graph.get(src, ()))

    ans_decomp = (
        ways("svr", "dac") * ways("dac", "fft") * ways("fft", "out")
        + ways("svr", "fft") * ways("fft", "dac") * ways("dac", "out")
    )
    assert ans == ans_decomp, f"Mismatch: {ans} != {ans_decomp}"
    return ans


EXAMPLE = """\
svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 2, f"Expected 2, got {solve(EXAMPLE)}"
    data = get_data(day=11, year=2025)
    print(solve(data))
