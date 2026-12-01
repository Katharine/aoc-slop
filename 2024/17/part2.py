from aocd import get_data
from part1 import parse, run_program


def solve(text: str) -> int:
    _, b, c, program = parse(text)
    candidates = [0]
    for length in range(1, len(program) + 1):
        target = program[-length:]
        next_candidates: list[int] = []
        for a_prefix in candidates:
            for d in range(8):
                cand = (a_prefix << 3) | d
                if cand == 0:
                    continue
                out, _, _, _ = run_program(cand, b, c, program)
                if out == target:
                    next_candidates.append(cand)
        candidates = next_candidates
    if not candidates:
        raise ValueError("No valid initial value for register A found")
    return min(candidates)


def _test() -> None:
    sample = """Register A: 2024
Register B: 0
Register C: 0

Program: 0,3,5,4,3,0"""
    ans = solve(sample)
    assert ans == 117440, f"Expected 117440, got {ans}"
    _, b, c, program = parse(sample)
    out, _, _, _ = run_program(ans, b, c, program)
    assert out == program


if __name__ == "__main__":
    _test()
    data = get_data(day=17, year=2024)
    ans = solve(data)
    _, b, c, program = parse(data)
    out, _, _, _ = run_program(ans, b, c, program)
    assert out == program, f"Verification failed: {out} != {program}"
    print(ans)
