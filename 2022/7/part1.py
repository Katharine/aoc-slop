from collections import defaultdict
from aocd import get_data


def parse_dir_sizes(text: str) -> dict[tuple[str, ...], int]:
    cwd: tuple[str, ...] = ()
    dirs: set[tuple[str, ...]] = {()}
    files: dict[tuple[tuple[str, ...], str], int] = {}

    for line in text.splitlines():
        if not line:
            continue
        if line.startswith("$ "):
            parts = line.split()
            cmd = parts[1]
            if cmd == "cd":
                arg = parts[2]
                if arg == "/":
                    cwd = ()
                elif arg == "..":
                    if cwd:
                        cwd = cwd[:-1]
                else:
                    cwd = cwd + (arg,)
                    dirs.add(cwd)
            elif cmd == "ls":
                pass
            else:
                raise ValueError(f"Unknown command: {line}")
        else:
            first, name = line.split()
            if first == "dir":
                dirs.add(cwd + (name,))
            else:
                files[(cwd, name)] = int(first)

    sizes: dict[tuple[str, ...], int] = {d: 0 for d in dirs}
    for (dir_path, _filename), size in files.items():
        for i in range(len(dir_path) + 1):
            sizes[dir_path[:i]] += size
    return sizes


def solve(text: str) -> int:
    sizes = parse_dir_sizes(text)
    return sum(s for s in sizes.values() if s <= 100000)


EXAMPLE = """$ cd /
$ ls
dir a
14848514 b.txt
8504156 c.dat
dir d
$ cd a
$ ls
dir e
29116 f
2557 g
62596 h.lst
$ cd e
$ ls
584 i
$ cd ..
$ cd ..
$ cd d
$ ls
4060174 j
8033020 d.log
5626152 d.ext
7214296 k
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 95437
    data = get_data(day=7, year=2022)
    print(solve(data))
