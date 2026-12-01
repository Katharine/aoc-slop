import heapq
from collections import defaultdict

from aocd import get_data


def solve(data: str) -> int:
    disk_map = data.strip()
    files: list[tuple[int, int, int]] = []  # (file_id, start, length)
    free_spans: list[tuple[int, int]] = []  # (start, length)

    pos = 0
    for i, ch in enumerate(disk_map):
        length = int(ch)
        if i % 2 == 0:
            files.append((i // 2, pos, length))
        else:
            if length > 0:
                if free_spans and free_spans[-1][0] + free_spans[-1][1] == pos:
                    prev_start, prev_len = free_spans[-1]
                    free_spans[-1] = (prev_start, prev_len + length)
                else:
                    free_spans.append((pos, length))
        pos += length

    heaps: dict[int, list[int]] = defaultdict(list)
    for start, length in free_spans:
        heapq.heappush(heaps[length], start)

    checksum = 0
    for fid, fstart, flen in reversed(files):
        if flen == 0:
            continue
        best_pos = fstart
        best_size = -1
        for size, h in heaps.items():
            if size >= flen and h and h[0] < best_pos:
                best_pos = h[0]
                best_size = size

        if best_size != -1:
            heapq.heappop(heaps[best_size])
            rem = best_size - flen
            if rem > 0:
                heapq.heappush(heaps[rem], best_pos + flen)
            final_start = best_pos
        else:
            final_start = fstart

        # Sum of (final_start + k) * fid for k in 0..flen-1
        checksum += fid * (flen * final_start + flen * (flen - 1) // 2)

    return checksum


def solve_brute(data: str) -> int:
    disk_map = data.strip()
    blocks: list[int] = []
    file_info: list[tuple[int, int, int]] = []
    for i, ch in enumerate(disk_map):
        length = int(ch)
        if i % 2 == 0:
            file_info.append((i // 2, len(blocks), length))
            blocks.extend([i // 2] * length)
        else:
            blocks.extend([-1] * length)

    for fid, fstart, flen in reversed(file_info):
        if flen == 0:
            continue
        run_start = -1
        run_len = 0
        for p in range(fstart):
            if blocks[p] == -1:
                if run_len == 0:
                    run_start = p
                run_len += 1
                if run_len == flen:
                    for k in range(flen):
                        blocks[run_start + k] = fid
                        blocks[fstart + k] = -1
                    break
            else:
                run_len = 0

    return sum(pos * fid for pos, fid in enumerate(blocks) if fid != -1)


if __name__ == "__main__":
    assert solve("2333133121414131402") == 2858
    assert solve_brute("2333133121414131402") == 2858

    import random
    rng = random.Random(42)
    for _ in range(50):
        s = "".join(str(rng.randint(0, 9)) for _ in range(rng.randint(1, 41)))
        assert solve(s) == solve_brute(s), f"Mismatch on {s}: {solve(s)} != {solve_brute(s)}"

    data = get_data(day=9, year=2024)
    print(solve(data))
