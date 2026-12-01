import heapq
from aocd import get_data

NEITHER = 0
TORCH = 1
CLIMBING = 2


def parse(text: str) -> tuple[int, tuple[int, int]]:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    depth = int(lines[0].split(":")[1].strip())
    tx, ty = map(int, lines[1].split(":")[1].strip().split(","))
    return depth, (tx, ty)


class Cave:
    def __init__(self, depth: int, tx: int, ty: int):
        self.depth = depth
        self.tx = tx
        self.ty = ty
        self.erosion: list[list[int]] = []
        self.region: list[list[int]] = []
        self.width = 0
        self.height = 0
        self._ensure(tx + 100, ty + 100)

    def _calc(self, x: int, y: int) -> int:
        if (x == 0 and y == 0) or (x == self.tx and y == self.ty):
            geo = 0
        elif y == 0:
            geo = x * 16807
        elif x == 0:
            geo = y * 48271
        else:
            geo = self.erosion[y][x - 1] * self.erosion[y - 1][x]
        return (geo + self.depth) % 20183

    def _ensure(self, max_x: int, max_y: int) -> None:
        new_w = max(self.width, max_x + 1)
        new_h = max(self.height, max_y + 1)
        if new_w == self.width and new_h == self.height:
            return
        if new_w > self.width:
            new_w = max(new_w, self.width + 64)
            for y in range(self.height):
                erow = self.erosion[y]
                rrow = self.region[y]
                for x in range(self.width, new_w):
                    e = self._calc(x, y)
                    erow.append(e)
                    rrow.append(e % 3)
            self.width = new_w
        if new_h > self.height:
            new_h = max(new_h, self.height + 64)
            for y in range(self.height, new_h):
                erow = []
                rrow = []
                self.erosion.append(erow)
                self.region.append(rrow)
                for x in range(self.width):
                    e = self._calc(x, y)
                    erow.append(e)
                    rrow.append(e % 3)
            self.height = new_h

    def region_type(self, x: int, y: int) -> int:
        if x >= self.width or y >= self.height:
            self._ensure(x, y)
        return self.region[y][x]


def solve(text: str) -> int:
    depth, (tx, ty) = parse(text)
    cave = Cave(depth, tx, ty)

    start = (0, 0, TORCH)
    goal = (tx, ty, TORCH)

    def h(x: int, y: int, tool: int) -> int:
        return abs(x - tx) + abs(y - ty) + (7 if tool != TORCH else 0)

    dist = {start: 0}
    pq = [(h(0, 0, TORCH), 0, 0, 0, TORCH)]

    while pq:
        _, g, x, y, tool = heapq.heappop(pq)
        state = (x, y, tool)
        if g > dist.get(state, 10**18):
            continue
        if state == goal:
            return g

        cur_type = cave.region_type(x, y)

        # Switch tool (valid tool != cur_type)
        other_tool = 3 - cur_type - tool
        ng = g + 7
        nstate = (x, y, other_tool)
        if ng < dist.get(nstate, 10**18):
            dist[nstate] = ng
            heapq.heappush(pq, (ng + h(x, y, other_tool), ng, x, y, other_tool))

        # Move to adjacent regions
        ng = g + 1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if nx < 0 or ny < 0:
                continue
            if cave.region_type(nx, ny) == tool:
                continue
            nstate = (nx, ny, tool)
            if ng < dist.get(nstate, 10**18):
                dist[nstate] = ng
                heapq.heappush(pq, (ng + h(nx, ny, tool), ng, nx, ny, tool))

    raise RuntimeError("Target unreachable")


if __name__ == "__main__":
    example = "depth: 510\ntarget: 10,10\n"
    ex_ans = solve(example)
    assert ex_ans == 45, f"Expected 45, got {ex_ans}"
    data = get_data(day=22, year=2018)
    print(solve(data))
