import numpy as np
from aocd import get_data


def min_period_fast(barcode: str) -> int:
    n = len(barcode)
    if n == 0:
        return 0

    arr = np.frombuffer(barcode.encode("ascii"), dtype=np.uint8)
    known = (arr != ord("?")).astype(np.float64)

    # Cross-correlation via FFT: corr(a, b)[d] = sum_i a[i] * b[i + d]
    # Using padded FFT of size >= 2*n
    size = 1 << (2 * n - 1).bit_length()

    def autocorr(vec: np.ndarray) -> np.ndarray:
        f = np.fft.rfft(vec, n=size)
        res = np.fft.irfft(f * np.conj(f), n=size)
        return np.rint(res[:n]).astype(np.int64)

    total_known_pairs = autocorr(known)
    same_color_pairs = np.zeros(n, dtype=np.int64)
    for ch in b"roygbv":
        vec = (arr == ch).astype(np.float64)
        if np.any(vec):
            same_color_pairs += autocorr(vec)

    bad = same_color_pairs != total_known_pairs

    for p in range(1, n + 1):
        if not np.any(bad[p::p]):
            return p
    return n


def verify_period(barcode: str, p: int) -> bool:
    n = len(barcode)
    for r in range(p):
        seen = None
        for i in range(r, n, p):
            c = barcode[i]
            if c != "?":
                if seen is None:
                    seen = c
                elif seen != c:
                    return False
    return True


def solve(data: str) -> int:
    barcode = "".join(data.split())
    return min_period_fast(barcode)


if __name__ == "__main__":
    example = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""
    ex_barcode = "".join(example.split())
    assert ex_barcode == "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    ex_ans = solve(example)
    assert ex_ans == 16, f"Expected 16, got {ex_ans}"
    assert verify_period(ex_barcode, ex_ans)

    data = get_data(day=4, year=2026)
    barcode = "".join(data.split())
    ans = min_period_fast(barcode)
    assert verify_period(barcode, ans)
    print(ans)
