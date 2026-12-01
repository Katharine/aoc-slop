import heapq
import re
from collections import defaultdict
from aocd import get_data

LINE_RE = re.compile(r"Step ([A-Z]) must be finished before step ([A-Z]) can begin\.")


def solve(data: str, workers: int = 5, base_duration: int = 60) -> int:
    prereqs: dict[str, set[str]] = defaultdict(set)
    dependents: dict[str, set[str]] = defaultdict(set)
    nodes: set[str] = set()

    for line in data.strip().splitlines():
        m = LINE_RE.fullmatch(line.strip())
        assert m is not None, f"Unexpected line: {line}"
        u, v = m.group(1), m.group(2)
        nodes.add(u)
        nodes.add(v)
        prereqs[v].add(u)
        dependents[u].add(v)

    ready = [n for n in nodes if not prereqs[n]]
    heapq.heapify(ready)

    in_progress: list[tuple[int, str]] = []
    time = 0
    done = 0

    while ready or in_progress:
        while ready and len(in_progress) < workers:
            step = heapq.heappop(ready)
            duration = base_duration + (ord(step) - ord("A") + 1)
            heapq.heappush(in_progress, (time + duration, step))

        time = in_progress[0][0]
        while in_progress and in_progress[0][0] == time:
            _, finished = heapq.heappop(in_progress)
            done += 1
            for nxt in dependents[finished]:
                prereqs[nxt].remove(finished)
                if not prereqs[nxt]:
                    heapq.heappush(ready, nxt)

    assert done == len(nodes), f"Cycle detected: {done} != {len(nodes)}"
    return time


EXAMPLE = """\
Step C must be finished before step A can begin.
Step C must be finished before step F can begin.
Step A must be finished before step B can begin.
Step A must be finished before step D can begin.
Step B must be finished before step E can begin.
Step D must be finished before step E can begin.
Step F must be finished before step E can begin.
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, workers=2, base_duration=0) == 15
    data = get_data(day=7, year=2018)
    print(solve(data, workers=5, base_duration=60))
