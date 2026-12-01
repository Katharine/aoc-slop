from aocd import get_data


def dance(moves_str: str, programs: str = "abcdefghijklmnop") -> str:
    progs = list(programs)
    n = len(progs)
    for move in moves_str.strip().split(","):
        if not move:
            continue
        kind = move[0]
        if kind == "s":
            x = int(move[1:]) % n
            if x:
                progs = progs[-x:] + progs[:-x]
        elif kind == "x":
            a, b = map(int, move[1:].split("/"))
            progs[a], progs[b] = progs[b], progs[a]
        elif kind == "p":
            a, b = move[1:].split("/")
            ia, ib = progs.index(a), progs.index(b)
            progs[ia], progs[ib] = progs[ib], progs[ia]
        else:
            raise ValueError(f"Unknown move: {move}")
    return "".join(progs)


def main() -> None:
    assert dance("s1,x3/4,pe/b", "abcde") == "baedc"
    data = get_data(day=16, year=2017)
    print(dance(data))


if __name__ == "__main__":
    main()
