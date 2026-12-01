from aocd import get_data


def hash_str(s: str) -> int:
    val = 0
    for ch in s:
        val = ((val + ord(ch)) * 17) % 256
    return val


def solve(data: str) -> int:
    boxes: list[dict[str, int]] = [{} for _ in range(256)]
    steps = data.replace("\n", "").replace("\r", "").split(",")
    for step in steps:
        if not step:
            continue
        if step.endswith("-"):
            label = step[:-1]
            boxes[hash_str(label)].pop(label, None)
        else:
            label, focal = step.split("=")
            boxes[hash_str(label)][label] = int(focal)

    total = 0
    for box_idx, box in enumerate(boxes):
        for slot_idx, focal in enumerate(box.values(), start=1):
            total += (box_idx + 1) * slot_idx * focal
    return total


if __name__ == "__main__":
    example = "rn=1,cm-,qp=3,cm=2,qp-,pc=4,ot=9,ab=5,pc-,pc=6,ot=7"
    assert solve(example) == 145

    data = get_data(day=15, year=2023)
    print(solve(data))
