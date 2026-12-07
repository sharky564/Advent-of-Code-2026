from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from collections import defaultdict
from utils import run_solver, dprint

TEST_INPUT = r'''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B'''
TEST_OUTPUT1 = '10185,13797'
TEST_OUTPUT2 = 0


def process_data(d: list[str]):
    cols = defaultdict(list)
    out = []
    for i, line in enumerate(d):
        name, rest = line.split(' is ', 1)
        if rest.startswith('at '):
            terms = [(name, 1)]
            out.append(tuple(map(int, rest[3:].split(','))))
        elif rest.startswith('between '):
            a, b = rest[8:].split(' and ')
            terms = [(name, -2), (a, 1), (b, 1)]
            out.append((0, 0))
        else:
            offset, other = rest.split(' from ')
            terms = [(name, 1), (other, -1)]
            out.append(tuple(map(int, offset.split(','))))
        for loc, k in terms:
            cols[loc].append((i, k))
    return cols, out

@run_solver("Part 1", submit_result=True, benchmark=True, tests=[(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> str:
    cols, B = process_data(d)
    I, K, W = [], [], []
    for entries in cols.values():
        for i, a in entries:
            for k, b in entries:
                I.append(i)
                K.append(k)
                W.append(a * b)
    G = coo_matrix((W, (I, K)), shape=(len(B), len(B))).tocsc()
    y = spsolve(G, B)
    x, yy = sum(a * y[i] for i, a in cols['SHOVEL'])
    return f'{int(round(x))},{int(round(yy))}'

@run_solver("Part 2", submit_result=True, benchmark=True, tests=[])
def part2(d: list[str]) -> str:
    cols, B = process_data(d)
    I, K, W = [], [], []
    for entries in cols.values():
        for i, a in entries:
            for k, b in entries:
                I.append(i)
                K.append(k)
                W.append(a * b)
    G = coo_matrix((W, (I, K)), shape=(len(B), len(B))).tocsc()
    y = spsolve(G, B)
    x, yy = sum(a * y[i] for i, a in cols['X'])
    return f'{int(round(x))},{int(round(yy))}'

if __name__ == '__main__':
    part1()
    part2()
