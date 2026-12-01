import re
from aocd import get_data

from part1 import OPCODES, exec_op, matching_opcodes

SAMPLE_RE = re.compile(
    r"Before:\s*\[(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\]\n"
    r"(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\n"
    r"After:\s*\[(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\]"
)


def parse_input(
    text: str,
) -> tuple[
    list[tuple[list[int], tuple[int, int, int, int], list[int]]],
    list[tuple[int, int, int, int]],
]:
    samples = []
    last_end = 0
    for m in SAMPLE_RE.finditer(text):
        nums = [int(x) for x in m.groups()]
        before = nums[0:4]
        instr = (nums[4], nums[5], nums[6], nums[7])
        after = nums[8:12]
        samples.append((before, instr, after))
        last_end = m.end()

    program_text = text[last_end:]
    assert "Before" not in program_text and "After" not in program_text
    program = []
    for line in program_text.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = [int(x) for x in line.split()]
        assert len(parts) == 4, line
        program.append((parts[0], parts[1], parts[2], parts[3]))
    return samples, program


def deduce_opcode_map(
    samples: list[tuple[list[int], tuple[int, int, int, int], list[int]]]
) -> dict[int, str]:
    candidates: dict[int, set[str]] = {op: set(OPCODES.keys()) for op in range(16)}
    for before, instr, after in samples:
        op = instr[0]
        candidates[op] &= matching_opcodes(before, instr, after)

    mapping: dict[int, str] = {}
    while len(mapping) < 16:
        progressed = False
        for op, names in candidates.items():
            if op not in mapping and len(names) == 1:
                name = next(iter(names))
                mapping[op] = name
                for other_op in candidates:
                    if other_op != op:
                        candidates[other_op].discard(name)
                progressed = True
        if not progressed:
            # Check if any opcode name has only one remaining candidate number
            for name in OPCODES:
                if name in mapping.values():
                    continue
                possible_ops = [op for op, names in candidates.items() if op not in mapping and name in names]
                if len(possible_ops) == 1:
                    op = possible_ops[0]
                    mapping[op] = name
                    candidates[op] = {name}
                    progressed = True
        if not progressed:
            raise RuntimeError(f"Could not uniquely deduce mapping: {candidates}")

    assert len(set(mapping.values())) == 16
    # Verify all samples match
    for before, (op, a, b, c), after in samples:
        assert exec_op(mapping[op], before, a, b, c) == after
    return mapping


def run_program(
    program: list[tuple[int, int, int, int]], mapping: dict[int, str]
) -> list[int]:
    regs = [0, 0, 0, 0]
    for op, a, b, c in program:
        res = exec_op(mapping[op], regs, a, b, c)
        assert res is not None
        regs = res
    return regs


def solve(text: str) -> int:
    samples, program = parse_input(text)
    mapping = deduce_opcode_map(samples)
    regs = run_program(program, mapping)
    return regs[0]


if __name__ == "__main__":
    data = get_data(day=16, year=2018)
    samples, program = parse_input(data)
    mapping = deduce_opcode_map(samples)
    print(f"Samples: {len(samples)}, Program lines: {len(program)}")
    print("Mapping:", dict(sorted(mapping.items())))
    regs = run_program(program, mapping)
    print("Final regs:", regs)
    print(regs[0])
