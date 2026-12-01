import heapq
from aocd import get_data

COSTS = (1, 10, 100, 1000)
ROOM_COLS = (2, 4, 6, 8)
HALL_STOPS = (0, 1, 3, 5, 7, 9, 10)
CHAR_TO_TYPE = {"A": 0, "B": 1, "C": 2, "D": 3}


def parse(text: str) -> tuple[tuple[int, ...], ...]:
    lines = text.splitlines()
    # Extract room rows (lines containing A-D)
    room_rows = []
    for line in lines:
        chars = [c for c in line if c in CHAR_TO_TYPE]
        if len(chars) == 4:
            room_rows.append([CHAR_TO_TYPE[c] for c in chars])
    # Transpose so rooms[r] is tuple from top (0) to bottom (depth-1)
    depth = len(room_rows)
    rooms = tuple(tuple(room_rows[d][r] for d in range(depth)) for r in range(4))
    return rooms


def solve(rooms_init: tuple[tuple[int, ...], ...]) -> int:
    depth = len(rooms_init[0])
    # State: (hallway tuple of length 11 with -1 for empty, rooms tuple of 4 tuples of length depth)
    start_hall = (-1,) * 11
    start_state = (start_hall, rooms_init)
    goal_rooms = tuple((r,) * depth for r in range(4))
    goal_state = (start_hall, goal_rooms)

    def path_clear(hall: tuple[int, ...], c1: int, c2: int) -> bool:
        if c1 < c2:
            for c in range(c1 + 1, c2 + 1):
                if hall[c] != -1:
                    return False
        else:
            for c in range(c2, c1):
                if hall[c] != -1:
                    return False
        return True

    def heuristic(state: tuple[tuple[int, ...], tuple[tuple[int, ...], ...]]) -> int:
        hall, rooms = state
        h = 0
        # Count how many amphipods of each type still need to enter their room
        need_enter = [0, 0, 0, 0]
        for c, a in enumerate(hall):
            if a != -1:
                h += abs(c - ROOM_COLS[a]) * COSTS[a]
                need_enter[a] += 1
        for r in range(4):
            room = rooms[r]
            # Find deepest wrong amphipod in room r
            deepest_wrong = -1
            for d in range(depth - 1, -1, -1):
                if room[d] != -1 and room[d] != r:
                    deepest_wrong = d
                    break
            for d in range(depth):
                a = room[d]
                if a == -1:
                    continue
                if a != r:
                    # Must leave room r (d+1 steps), travel to room a
                    h += (d + 1 + abs(ROOM_COLS[r] - ROOM_COLS[a])) * COSTS[a]
                    need_enter[a] += 1
                elif d < deepest_wrong:
                    # Same type as room, but blocking a wrong amphipod underneath:
                    # Must leave room r (d+1), step aside at least 1 each way (+2), and re-enter
                    h += (d + 1 + 2) * COSTS[a]
                    need_enter[a] += 1
        # Add minimum vertical entry steps: if k amphipods must enter room a,
        # they must occupy at least depths 1..k -> sum 1..k = k*(k+1)//2
        for a in range(4):
            k = need_enter[a]
            if k:
                h += (k * (k + 1) // 2) * COSTS[a]
        return h

    pq = [(heuristic(start_state), 0, start_state)]
    dist = {start_state: 0}

    while pq:
        f, g, state = heapq.heappop(pq)
        if state == goal_state:
            return g
        if g > dist.get(state, 10**18):
            continue

        hall, rooms = state

        # Check if any amphipod can move directly into its destination room (greedy optimal move)
        moved_home = False

        # 1. From hallway into destination room
        for c in HALL_STOPS:
            a = hall[c]
            if a == -1:
                continue
            dest_room = rooms[a]
            # Room must only contain -1 or a
            if all(x == -1 or x == a for x in dest_room):
                dest_col = ROOM_COLS[a]
                if path_clear(hall, c, dest_col):
                    # Deepest empty slot
                    target_d = depth - 1
                    while dest_room[target_d] != -1:
                        target_d -= 1
                    steps = abs(c - dest_col) + target_d + 1
                    ng = g + steps * COSTS[a]
                    new_hall = hall[:c] + (-1,) + hall[c + 1 :]
                    new_dest = dest_room[:target_d] + (a,) + dest_room[target_d + 1 :]
                    new_rooms = rooms[:a] + (new_dest,) + rooms[a + 1 :]
                    nstate = (new_hall, new_rooms)
                    if ng < dist.get(nstate, 10**18):
                        dist[nstate] = ng
                        heapq.heappush(pq, (ng + heuristic(nstate), ng, nstate))
                    moved_home = True
                    break

        if moved_home:
            continue

        # 2. From a room directly into its destination room
        for r in range(4):
            room = rooms[r]
            # Skip if room only contains empty or settled amphipods of type r
            if all(x == -1 or x == r for x in room):
                continue
            # Find top amphipod
            top_d = 0
            while room[top_d] == -1:
                top_d += 1
            a = room[top_d]
            if a == r:
                continue
            dest_room = rooms[a]
            if all(x == -1 or x == a for x in dest_room):
                c1 = ROOM_COLS[r]
                c2 = ROOM_COLS[a]
                if path_clear(hall, c1, c2):
                    target_d = depth - 1
                    while dest_room[target_d] != -1:
                        target_d -= 1
                    steps = (top_d + 1) + abs(c1 - c2) + (target_d + 1)
                    ng = g + steps * COSTS[a]
                    new_src = room[:top_d] + (-1,) + room[top_d + 1 :]
                    new_dest = dest_room[:target_d] + (a,) + dest_room[target_d + 1 :]
                    r_list = list(rooms)
                    r_list[r] = new_src
                    r_list[a] = new_dest
                    nstate = (hall, tuple(r_list))
                    if ng < dist.get(nstate, 10**18):
                        dist[nstate] = ng
                        heapq.heappush(pq, (ng + heuristic(nstate), ng, nstate))
                    moved_home = True
                    break

        if moved_home:
            continue

        # 3. Otherwise, move top amphipod of any unsettled room to any reachable hallway stop
        for r in range(4):
            room = rooms[r]
            if all(x == -1 or x == r for x in room):
                continue
            top_d = 0
            while room[top_d] == -1:
                top_d += 1
            a = room[top_d]
            src_col = ROOM_COLS[r]
            new_src = room[:top_d] + (-1,) + room[top_d + 1 :]
            new_rooms = rooms[:r] + (new_src,) + rooms[r + 1 :]

            # Walk left from src_col
            for c in range(src_col - 1, -1, -1):
                if hall[c] != -1:
                    break
                if c in (2, 4, 6, 8):
                    continue
                steps = (top_d + 1) + (src_col - c)
                ng = g + steps * COSTS[a]
                new_hall = hall[:c] + (a,) + hall[c + 1 :]
                nstate = (new_hall, new_rooms)
                if ng < dist.get(nstate, 10**18):
                    dist[nstate] = ng
                    heapq.heappush(pq, (ng + heuristic(nstate), ng, nstate))

            # Walk right from src_col
            for c in range(src_col + 1, 11):
                if hall[c] != -1:
                    break
                if c in (2, 4, 6, 8):
                    continue
                steps = (top_d + 1) + (c - src_col)
                ng = g + steps * COSTS[a]
                new_hall = hall[:c] + (a,) + hall[c + 1 :]
                nstate = (new_hall, new_rooms)
                if ng < dist.get(nstate, 10**18):
                    dist[nstate] = ng
                    heapq.heappush(pq, (ng + heuristic(nstate), ng, nstate))

    raise RuntimeError("No solution found")


def main() -> None:
    example = """#############
#...........#
###B#C#B#D###
  #A#D#C#A#
  #########
"""
    ex_ans = solve(parse(example))
    assert ex_ans == 12521, f"Expected 12521, got {ex_ans}"

    data = get_data(day=23, year=2021)
    print(solve(parse(data)))


if __name__ == "__main__":
    main()
