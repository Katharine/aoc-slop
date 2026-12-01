from collections import deque
import re
from aocd import get_data


class IntcodeVM:
    def __init__(self, mem, ip=0, rb=0):
        self.mem = dict(mem) if isinstance(mem, dict) else {i: v for i, v in enumerate(mem)}
        self.ip = ip
        self.rb = rb
        self.halted = False
        self.in_buf = deque()

    def clone(self):
        vm = IntcodeVM(self.mem, self.ip, self.rb)
        vm.halted = self.halted
        vm.in_buf = deque(self.in_buf)
        return vm

    def send_line(self, line: str):
        for ch in line + "\n":
            self.in_buf.append(ord(ch))

    def run(self, max_steps=500_000):
        mem = self.mem
        ip = self.ip
        rb = self.rb
        out = []
        steps = 0

        while steps < max_steps:
            steps += 1
            instr = mem.get(ip, 0)
            op = instr % 100
            m1 = (instr // 100) % 10
            m2 = (instr // 1000) % 10
            m3 = (instr // 10000) % 10

            if op == 99:
                self.halted = True
                break

            def get_val(offset, mode):
                v = mem.get(ip + offset, 0)
                if mode == 0:
                    return mem.get(v, 0)
                if mode == 1:
                    return v
                if mode == 2:
                    return mem.get(rb + v, 0)
                raise ValueError(f"Unknown read mode {mode}")

            def get_addr(offset, mode):
                v = mem.get(ip + offset, 0)
                if mode == 0:
                    return v
                if mode == 2:
                    return rb + v
                raise ValueError(f"Unknown write mode {mode}")

            if op == 1:
                mem[get_addr(3, m3)] = get_val(1, m1) + get_val(2, m2)
                ip += 4
            elif op == 2:
                mem[get_addr(3, m3)] = get_val(1, m1) * get_val(2, m2)
                ip += 4
            elif op == 3:
                if not self.in_buf:
                    break
                mem[get_addr(1, m1)] = self.in_buf.popleft()
                ip += 2
            elif op == 4:
                out.append(get_val(1, m1))
                ip += 2
            elif op == 5:
                ip = get_val(2, m2) if get_val(1, m1) != 0 else ip + 3
            elif op == 6:
                ip = get_val(2, m2) if get_val(1, m1) == 0 else ip + 3
            elif op == 7:
                mem[get_addr(3, m3)] = 1 if get_val(1, m1) < get_val(2, m2) else 0
                ip += 4
            elif op == 8:
                mem[get_addr(3, m3)] = 1 if get_val(1, m1) == get_val(2, m2) else 0
                ip += 4
            elif op == 9:
                rb += get_val(1, m1)
                ip += 2
            else:
                raise ValueError(f"Unknown opcode {op} at ip={ip}")

        self.ip = ip
        self.rb = rb
        timed_out = steps >= max_steps and not self.halted
        text = "".join(chr(c) if 0 <= c < 128 else f"<{c}>" for c in out)
        return text, timed_out


OPPOSITE = {"north": "south", "south": "north", "east": "west", "west": "east"}


def parse_room(text: str):
    # Note: if ejected from Pressure-Sensitive Floor, multiple "== Room ==" blocks appear.
    blocks = re.split(r"(?=== .+ ==)", text)
    rooms = []
    for block in blocks:
        m = re.search(r"== (.+?) ==", block)
        if not m:
            continue
        name = m.group(1)
        doors = []
        items = []
        section = None
        for line in block.splitlines():
            if line == "Doors here lead:":
                section = "doors"
            elif line == "Items here:":
                section = "items"
            elif line.startswith("- "):
                if section == "doors":
                    doors.append(line[2:])
                elif section == "items":
                    items.append(line[2:])
            elif line.strip() == "":
                section = None
        rooms.append((name, doors, items, block))
    return rooms


def solve(data: str) -> str:
    program = [int(x) for x in data.strip().split(",")]
    start_vm = IntcodeVM(program)
    out, _ = start_vm.run()
    start_rooms = parse_room(out)
    start_name, start_doors, start_items, _ = start_rooms[-1]

    # BFS to map all rooms (without picking up items)
    visited = {start_name: {"doors": start_doors, "items": start_items, "path": [], "vm": start_vm.clone()}}
    edges = {}  # (room, dir) -> next_room
    checkpoint_room = None
    floor_dir = None

    queue = deque([start_name])
    while queue:
        room = queue.popleft()
        info = visited[room]
        for d in info["doors"]:
            vm = info["vm"].clone()
            vm.send_line(d)
            text, timed_out = vm.run()
            if timed_out or vm.halted:
                continue
            rooms = parse_room(text)
            if not rooms:
                continue
            if len(rooms) > 1 or "Alert!" in text:
                # Hit pressure-sensitive floor and got ejected back
                checkpoint_room = room
                floor_dir = d
                continue
            next_name, next_doors, next_items, _ = rooms[-1]
            edges[(room, d)] = next_name
            if next_name not in visited:
                visited[next_name] = {
                    "doors": next_doors,
                    "items": next_items,
                    "path": info["path"] + [d],
                    "vm": vm.clone(),
                }
                queue.append(next_name)

    # Identify safe items by testing taking each item and trying to leave its room
    safe_items = []  # list of (item_name, path_to_room)
    for room, info in visited.items():
        for item in info["items"]:
            vm = info["vm"].clone()
            vm.send_line(f"take {item}")
            text, timed_out = vm.run(max_steps=200_000)
            if timed_out or vm.halted or "Command?" not in text:
                continue
            # Try moving out of the room to check for magnet / movement traps
            moved_ok = False
            for d in info["doors"]:
                if room == checkpoint_room and d == floor_dir:
                    continue
                vm2 = vm.clone()
                vm2.send_line(d)
                text2, timed_out2 = vm2.run(max_steps=200_000)
                if not timed_out2 and not vm2.halted and "Command?" in text2:
                    rooms2 = parse_room(text2)
                    if rooms2 and rooms2[-1][0] != room:
                        moved_ok = True
                        break
            if moved_ok:
                safe_items.append((item, info["path"]))

    # Collect all safe items on a single VM instance and travel to the Security Checkpoint
    vm = start_vm.clone()
    for item, path in safe_items:
        for d in path:
            vm.send_line(d)
            vm.run()
        vm.send_line(f"take {item}")
        vm.run()
        for d in reversed(path):
            vm.send_line(OPPOSITE[d])
            vm.run()

    # Move to checkpoint
    assert checkpoint_room is not None and floor_dir is not None, "Checkpoint not found"
    for d in visited[checkpoint_room]["path"]:
        vm.send_line(d)
        vm.run()

    items = [item for item, _ in safe_items]
    n = len(items)

    # Drop all items first or use Gray code starting from carrying all items
    carrying = (1 << n) - 1
    prev_gray = 0

    def try_enter(cur_vm):
        test_vm = cur_vm.clone()
        test_vm.send_line(floor_dir)
        text, timed_out = test_vm.run()
        if not timed_out and "Alert!" not in text:
            m = re.search(r"(\d+)", text)
            if m:
                return m.group(1), text
        return None, text

    # Test carrying all items first
    ans, text = try_enter(vm)
    if ans is not None:
        return ans

    # Iterate through all remaining subsets via Gray code (1 take/drop per step)
    for step in range(1, 1 << n):
        gray = step ^ (step >> 1)
        diff = gray ^ prev_gray
        bit = diff.bit_length() - 1
        item = items[bit]
        if (carrying >> bit) & 1:
            vm.send_line(f"drop {item}")
            carrying ^= 1 << bit
        else:
            vm.send_line(f"take {item}")
            carrying ^= 1 << bit
        vm.run()
        prev_gray = gray

        ans, text = try_enter(vm)
        if ans is not None:
            return ans

    raise RuntimeError("No valid item combination found")


def main():
    data = get_data(day=25, year=2019)
    print(solve(data))


if __name__ == "__main__":
    main()
