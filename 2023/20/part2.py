import math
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


def solve(data: str) -> int:
    modules, inputs = parse(data)

    # rx is fed by a single conjunction module whose inputs are driven by
    # independent cyclic subgraphs.
    rx_inputs = inputs["rx"]
    assert len(rx_inputs) == 1
    feeder = rx_inputs[0]
    assert modules[feeder][0] == "&"
    watched = set(inputs[feeder])

    ff_state = {name: False for name, (kind, _) in modules.items() if kind == "%"}
    conj_mem = {
        name: {src: False for src in inputs.get(name, [])}
        for name, (kind, _) in modules.items()
        if kind == "&"
    }

    first_high = {}
    second_high = {}
    press = 0

    while len(second_high) < len(watched):
        press += 1
        q = deque([("button", "broadcaster", False)])
        while q:
            src, dst, pulse = q.popleft()
            if dst == feeder and pulse and src in watched:
                if src not in first_high:
                    first_high[src] = press
                elif src not in second_high:
                    second_high[src] = press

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

    periods = []
    for src in watched:
        period = second_high[src] - first_high[src]
        assert first_high[src] == period, f"Non-zero phase offset for {src}"
        periods.append(period)

    return math.lcm(*periods)


if __name__ == "__main__":
    data = get_data(day=20, year=2023)
    print(solve(data))
