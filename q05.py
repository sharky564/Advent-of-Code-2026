from utils import run_solver, dprint

TEST_INPUT = r'''[9] [*9] [/2] [1->9] [oct] [bksp]'''
TEST_OUTPUT1 = 4268
TEST_OUTPUT2 = 35332647

def process_data(d: list[str]):
    ops = []
    for button in d[0].split():
        s = button[1:-1]
        if s == 'bksp':
            ops.append(lambda x: x // 10)
        elif s == 'oct':
            ops.append(lambda x: int(f'{x:o}'))
        elif '->' in s:
            a, b = (str(int(v)) for v in s.split('->'))
            ops.append(lambda x, a=a, b=b: int(str(x).replace(a, b)))
        elif s[0] == '/':
            ops.append(lambda x, k=int(s[1:]): x // k)
        elif s[0] == '*':
            ops.append(lambda x, k=int(s[1:]): x * k)
        else:
            ops.append(lambda x, k=int(s): x * 10 + k)
    return ops

@run_solver("Part 1", submit_result=True, benchmark=True, tests=[(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    ops = process_data(d)
    level, pos = {0}, {0}
    for _ in range(3):
        level = {f(x) for x in level for f in ops}
        pos |= level
    return sum(pos)

@run_solver("Part 2", submit_result=True, benchmark=True, tests=[(TEST_INPUT, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    ops = process_data(d)
    seen, queue = {0}, [0]
    for x in queue:
        for f in ops:
            y = f(x)
            if y < 10000 and y not in seen:
                seen.add(y)
                queue.append(y)
    return sum(seen)

if __name__ == '__main__':
    part1()
    part2()
