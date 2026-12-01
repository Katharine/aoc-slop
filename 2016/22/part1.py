import re
from aocd import get_data

NODE_RE = re.compile(
    r"/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T\s+(\d+)%"
)


def parse_nodes(text: str) -> list[tuple[int, int, int, int, int]]:
    nodes = []
    for line in text.splitlines():
        m = NODE_RE.match(line.strip())
        if m:
            x, y, size, used, avail, _ = map(int, m.groups())
            nodes.append((x, y, size, used, avail))
    return nodes


def solve(text: str) -> int:
    nodes = parse_nodes(text)
    count = 0
    for i, (_, _, _, used_a, _) in enumerate(nodes):
        if used_a == 0:
            continue
        for j, (_, _, _, _, avail_b) in enumerate(nodes):
            if i != j and used_a <= avail_b:
                count += 1
    return count


if __name__ == "__main__":
    data = get_data(day=22, year=2016)
    print(solve(data))
