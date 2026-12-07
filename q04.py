import numpy as np
from scipy import fft as sfft

from utils import run_solver, dprint

TEST_INPUT1 = r'''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???'''
TEST_INPUT2 = r'''rro??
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
?r??v?r'''
TEST_OUTPUT1 = 16
TEST_OUTPUT2 = 16

COLOURS = b'roygbv'


def _table(dtype):
    t = np.zeros((3, 256), dtype)
    for i, c in enumerate(COLOURS):
        t[:, c] = 1, np.cos(i * np.pi / 3), np.sin(i * np.pi / 3)
    return t


LUT32, LUT64 = _table(np.float32), _table(np.float64)
ONEHOT = np.zeros(256, np.uint8)
ONEHOT[list(COLOURS)] = 1 << np.arange(6)


def clash_lags(codes: np.ndarray, D: int) -> bytes:
    size = sfft.next_fast_len(len(codes) + D, real=True)
    lut = LUT32 if size <= 1 << 17 else LUT64
    F = sfft.rfft(lut[:, codes], size)
    P = F[0].real ** 2
    P += F[0].imag ** 2
    P -= F[1].real ** 2
    P -= F[1].imag ** 2
    P -= F[2].real ** 2
    P -= F[2].imag ** 2
    return (sfft.irfft(P, size)[:D + 1] > 0.25).tobytes()


def is_period(onehot: np.ndarray, k: int) -> bool:
    w = k * max(1, 2048 // k)
    pad = -len(onehot) % w
    if pad:
        onehot = np.concatenate((onehot, np.zeros(pad, np.uint8)))
    seen = np.bitwise_or.reduce(onehot.reshape(-1, w), axis=0)
    if w != k:
        seen = np.bitwise_or.reduce(seen.reshape(-1, k), axis=0)
    return not (seen & (seen - 1)).any()


def min_period(b: str, spec: int = 8) -> int:
    raw = b.encode()
    n = len(raw)
    if n < 2:
        return n
    codes = np.frombuffer(raw, np.uint8)
    onehot = ONEHOT[codes]
    passes = [(n, n - 1)]
    D = n // spec if spec else 0
    while D >= 128:
        passes.append((2 * D, D))
        D //= 4

    for m, D in reversed(passes):
        clash = clash_lags(codes[:m], D)
        misses = 0
        k = clash.find(0, 1)
        while k != -1:
            if 1 not in clash[2 * k::k]:
                if is_period(onehot, k):
                    return k
                misses += 1
                if misses == 3 and D < n - 1:
                    break
            k = clash.find(0, k + 1)
    return n


def process_data(d: list[str]):
    return d

@run_solver("Part 1", submit_result=True, benchmark=True, tests=[(TEST_INPUT1, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    t = 0
    for b in data:
        n = len(b)
        for k in range(1, n + 1):
            for i in range(k, n):
                c = b[i]
                if c == '?':
                    continue
                j = i - k
                while j >= 0 and b[j] == '?':
                    j -= k
                if j >= 0 and b[j] != c:
                    break
            else:
                t += k
                break
    return t

@run_solver("Part 2", submit_result=True, benchmark=True, tests=[(TEST_INPUT2, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    return min_period(''.join(process_data(d)))

if __name__ == '__main__':
    part1()
    part2()