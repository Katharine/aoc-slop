from collections import deque
import hashlib
from aocd import get_data

OPEN_CHARS = {"b", "c", "d", "e", "f"}
DIRS = (
    ("U", -1, 0),
    ("D", 1, 0),
    ("L", 0, -1),
    ("R", 0, 1),
)


def solve(passcode: str) -> str | None:
    passcode = passcode.strip()
    queue = deque([(0, 0, "")])
    while queue:
        r, c, path = queue.popleft()
        if r == 3 and c == 3:
            return path
        digest = hashlib.md5((passcode + path).encode()).hexdigest()[:4]
        for ch, (move, dr, dc) in zip(digest, DIRS):
            if ch in OPEN_CHARS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < 4 and 0 <= nc < 4:
                    queue.append((nr, nc, path + move))
    return None


if __name__ == "__main__":
    assert solve("hijkl") is None
    assert solve("ihgpwlah") == "DDRRRD"
    assert solve("kglvqrro") == "DDUDRLRRUDRD"
    assert solve("ulqzkmiv") == "DRURDRUDDLLDLUURRDULRLDUUDDDRR"

    data = get_data(day=17, year=2016)
    print(solve(data))
