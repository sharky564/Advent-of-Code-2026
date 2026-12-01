from utils import run_solver, dprint

TEST_INPUT = r''''''
TEST_OUTPUT1 = 0
TEST_OUTPUT2 = 0

def process_data(d: list[str]):
    return d

@run_solver("Part 1", submit_result=False, tests=[(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    return None

@run_solver("Part 2", submit_result=False, tests=[(TEST_INPUT, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    data = process_data(d)
    return None

if __name__ == '__main__':
    part1()
    part2()
