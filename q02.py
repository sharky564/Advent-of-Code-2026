from utils import run_solver, dprint

TEST_INPUT1 = ['obbvb', 'roygbv', 'vbgyor', 'vvvvvv']
TEST_OUTPUT1 = [16, 11, 30, 35]
TEST_INPUT2 = ['rybryb', 'vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv']
TEST_OUTPUT2 = [32, 33, 55, 103]

ORDER = 'roygbv'
UP = [a + b for i, a in enumerate(ORDER) for b in ORDER[i + 1:]]  # the 15 pairs that move forward without wrapping

def process_data(d: list[str]):
    return d[0]

@run_solver("Part 1", submit_result=True, benchmark=True, tests=[*zip(TEST_INPUT1, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    s = 'r' + data
    return ORDER.index(s[-1]) + 6 * (len(s) - 1 - sum(map(('r' + data).count, UP)))

@run_solver("Part 2", submit_result=True, benchmark=True, tests=[*zip(TEST_INPUT2, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    data = process_data(d)
    return 6 * len(data) - next((5 - i for i, ch in enumerate('oygbv') if ch in data), 0)

if __name__ == '__main__':
    part1()
    part2()
