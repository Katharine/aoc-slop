import re
from aocd import get_data


def parse(data: str):
    blocks = data.strip().replace("\r\n", "\n").split("\n\n")
    header = blocks[0]
    start_state = re.search(r"Begin in state (\w+)\.", header).group(1)
    steps = int(re.search(r"after (\d+) steps\.", header).group(1))

    raw_states = {}
    for block in blocks[1:]:
        state = re.search(r"In state (\w+):", block).group(1)
        rules = {}
        matches = re.findall(
            r"If the current value is ([01]):\s*"
            r"- Write the value ([01])\.\s*"
            r"- Move one slot to the (left|right)\.\s*"
            r"- Continue with state (\w+)\.",
            block,
        )
        for cur_val, write_val, direction, next_state in matches:
            rules[int(cur_val)] = (
                int(write_val),
                -1 if direction == "left" else 1,
                next_state,
            )
        assert 0 in rules and 1 in rules, f"Incomplete rules for state {state}"
        raw_states[state] = rules

    state_names = sorted(raw_states.keys())
    state_to_id = {name: i for i, name in enumerate(state_names)}

    # Flat lookup tables indexed by (state_id << 1) | val
    write_tbl = [0] * (2 * len(state_names))
    move_tbl = [0] * (2 * len(state_names))
    next_tbl = [0] * (2 * len(state_names))

    for name, rules in raw_states.items():
        sid = state_to_id[name]
        for val in (0, 1):
            w, m, nxt = rules[val]
            idx = (sid << 1) | val
            write_tbl[idx] = w
            move_tbl[idx] = m
            next_tbl[idx] = state_to_id[nxt]

    return state_to_id[start_state], steps, write_tbl, move_tbl, next_tbl


def solve(data: str) -> int:
    state, steps, write_tbl, move_tbl, next_tbl = parse(data)

    # Use a bytearray tape that grows dynamically if needed
    size = min(max(steps * 2 + 1, 1024), 100_000)
    tape = bytearray(size)
    pos = size // 2

    for _ in range(steps):
        idx = (state << 1) | tape[pos]
        tape[pos] = write_tbl[idx]
        pos += move_tbl[idx]
        state = next_tbl[idx]
        if pos < 0:
            pad = len(tape)
            tape = bytearray(pad) + tape
            pos += pad
        elif pos >= len(tape):
            tape.extend(bytearray(len(tape)))

    return sum(tape)


EXAMPLE = """\
Begin in state A.
Perform a diagnostic checksum after 6 steps.

In state A:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state B.
  If the current value is 1:
    - Write the value 0.
    - Move one slot to the left.
    - Continue with state B.

In state B:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the left.
    - Continue with state A.
  If the current value is 1:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state A.
"""


if __name__ == "__main__":
    ex_ans = solve(EXAMPLE)
    assert ex_ans == 3, f"Expected 3, got {ex_ans}"
    data = get_data(day=25, year=2017)
    print(solve(data))
