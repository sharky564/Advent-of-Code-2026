from math import isqrt
from utils import run_solver, dprint

TEST_INPUT = r'''Seed: abcde
Password start: 60
Password length: 8'''
TEST_OUTPUT1 = 'dceacbed'
TEST_OUTPUT2 = 'edebcaac'

def process_data(d: list[str]):
    out = (d[0].split(': ')[1], int(d[1].split(': ')[1]), int(d[2].split(': ')[1]))
    return out

def pwd(seed, start, length):
    t = len(seed)
    def f(lo, hi):
        if hi <= t:
            return seed[lo - 1:hi]
        if lo <= t:
            return seed[lo - 1:] + f(t + 1, hi)
        k = (isqrt(8 * (lo - t) - 7) + 1) // 2
        end = t + k * (k + 1) // 2
        K = k + end
        h = min(hi, end)
        out = f(K - h, K - lo)[::-1]
        return out + f(end + 1, hi) if hi > end else out
    return f(start, start + length - 1)

@run_solver("Part 1", submit_result=True, benchmark=True, tests=[(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    return pwd(*data)


@run_solver("Part 2", submit_result=True, benchmark=True, tests=[(TEST_INPUT, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    data = process_data(d)
    seed, start, length = data
    return pwd(seed, start + 100000000000000, length)

if __name__ == '__main__':
    part1()
    part2()
