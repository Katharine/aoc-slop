from collections import deque
from aocd import get_data


def parse(data: str):
    modules = {}
    inputs = {}
    for line in data.strip().splitlines():
        lhs, rhs = line.split(" -> ")
        dests = rhs.split(", ")
        if lhs == "broadcaster":
            kind, name = "broadcaster", "broadcaster"
        else:
            kind, name = lhs[0], lhs[1:]
        modules[name] = (kind, dests)
        for d in dests:
            inputs.setdefault(d, []).append(name)
    return modules, inputs


def solve(data: str, pushes: int = 1000) -> int:
    modules, inputs = parse(data)
    ff_state = {name: False for name, (kind, _) in modules.items() if kind == "%"}
    conj_mem = {
        name: {src: False for src in inputs.get(name, [])}
        for name, (kind, _) in modules.items()
        if kind == "&"
    }

    low_count = 0
    high_count = 0

    for _ in range(pushes):
        q = deque([("button", "broadcaster", False)])
        while q:
            src, dst, pulse = q.popleft()
            if pulse:
                high_count += 1
            else:
                low_count += 1

            if dst not in modules:
                continue

            kind, dests = modules[dst]
            if kind == "broadcaster":
                for nxt in dests:
                    q.append((dst, nxt, pulse))
            elif kind == "%":
                if not pulse:
                    ff_state[dst] = not ff_state[dst]
                    out = ff_state[dst]
                    for nxt in dests:
                        q.append((dst, nxt, out))
            elif kind == "&":
                conj_mem[dst][src] = pulse
                out = not all(conj_mem[dst].values())
                for nxt in dests:
                    q.append((dst, nxt, out))

    return low_count * high_count


if __name__ == "__main__":
    ex1 = """broadcaster -> a, b, c
%a -> b
%b -> c
%c -> inv
&inv -> a"""
    assert solve(ex1) == 32000000

    ex2 = """broadcaster -> a
%a -> inv, con
&inv -> b
%b -> con
&con -> output"""
    assert solve(ex2) == 11687500

    data = get_data(day=20, year=2023)
    print(solve(data))
