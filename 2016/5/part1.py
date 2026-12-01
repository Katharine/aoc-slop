import hashlib
from aocd import get_data


def solve(door_id: str) -> str:
    door_id = door_id.strip()
    base = hashlib.md5(door_id.encode())
    hex_chars = "0123456789abcdef"
    password = []
    i = 0
    while len(password) < 8:
        h = base.copy()
        h.update(str(i).encode())
        d = h.digest()
        if d[0] == 0 and d[1] == 0 and d[2] < 16:
            password.append(hex_chars[d[2]])
        i += 1
    return "".join(password)


if __name__ == "__main__":
    assert solve("abc") == "18f47a30"
    data = get_data(day=5, year=2016)
    print(solve(data))
