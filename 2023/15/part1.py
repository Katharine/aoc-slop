from aocd import get_data


def hash_str(s: str) -> int:
    val = 0
    for ch in s:
        val = ((val + ord(ch)) * 17) % 256
    return val


def solve(data: str) -> int:
    steps = data.replace("\n", "").replace("\r", "").split(",")
    return sum(hash_str(step) for step in steps if step)


if __name__ == "__main__":
    assert hash_str("HASH") == 52
    example = "rn=1,cm-,qp=3,cm=2,qp-,pc=4,ot=9,ab=5,pc-,pc=6,ot=7"
    assert solve(example) == 1320

    data = get_data(day=15, year=2023)
    print(solve(data))
