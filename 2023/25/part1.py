from collections import deque
import networkx as nx
from aocd import get_data


def parse(data: str) -> nx.Graph:
    G = nx.Graph()
    for line in data.strip().splitlines():
        left, right = line.split(": ")
        for node in right.split():
            G.add_edge(left, node, capacity=1)
    return G


def solve(data: str) -> int:
    G = parse(data)
    assert nx.is_connected(G)
    nodes = sorted(G.nodes())
    s = nodes[0]

    # Order other nodes by decreasing BFS distance from s so the farthest
    # nodes (most likely in the other partition) are tested first.
    dist = nx.single_source_shortest_path_length(G, s)
    candidates = sorted((n for n in nodes if n != s), key=lambda n: -dist[n])

    for t in candidates:
        cut_value, (part1, part2) = nx.minimum_cut(G, s, t)
        if cut_value == 3:
            assert len(part1) + len(part2) == G.number_of_nodes()
            assert nx.is_connected(G.subgraph(part1))
            assert nx.is_connected(G.subgraph(part2))
            return len(part1) * len(part2)

    raise RuntimeError("No cut of size 3 found")


EXAMPLE = """\
jqt: rhn xhk nvd
rsh: frs pzl lsr
xhk: hfx
cmg: qnr nvd lhk bvb
rhn: xhk bvb hfx
bvb: xhk hfx
pzl: lsr hfx nvd
qnr: nvd
ntq: jqt hfx bvb xhk
nvd: lhk
lsr: lhk
rzs: qnr cmg lsr rsh
frs: qnr lhk lsr
"""


if __name__ == "__main__":
    ex = solve(EXAMPLE)
    assert ex == 54, f"Expected 54, got {ex}"
    data = get_data(day=25, year=2023)
    print(solve(data))
