from utils import run_solver, dprint
from collections import Counter
from math import prod

TEST_INPUT = r'''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''
TEST_OUTPUT1 = 186276
TEST_OUTPUT2 = 193050

def process_data(d: list[str]):
    return Counter(d)

@run_solver("Part 1", submit_result=True, benchmark=True, tests=[(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    return prod(map(int, sorted(data, key=data.get, reverse=True)[:3]))

@run_solver("Part 2", submit_result=True, benchmark=True, tests=[(TEST_INPUT, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    data = process_data(d)
    return prod(map(int, sorted(data, key=data.get)[:3]))

if __name__ == '__main__':
    part1()
    part2()
