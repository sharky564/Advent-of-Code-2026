from utils import run_solver, dprint

TEST_INPUTS1 = [
    r'''#...#
.....
.....
.....
#...#''', r'''.#..#
.....
.....
.#..#
.....''', r'''.....
.....
.##..
.##..
.....''', r'''#.###
.##.#
##.##
.#.#.
.##.#''', r'''#..#
.##.
.##.
#..#''', r'''#...#
.....
..#.#
.....
#.#.#''', r'''#...#..
.......
..#...#
.......
#...#..
.......
..#...#''', r'''.##..
.##.#
.....
#.##.
..##.''', r'''#.#.#
.....
#.#.#
.....
#.#.#''', r'''#####
#####
#####
#####
#####'''
]
TEST_OUTPUT1 = [1, 1, 1, 1, 2, 2, 2, 2, 5, 30]
TEST_INPUTS2 = [
    r'''#...#
.....
.....
.....
#...#''', r'''.#...
....#
.....
#....
...#.''', r'''..#..
.....
#...#
.....
..#..''', r'''....#..
.......
#......
.......
......#
.......
..#....''', r'''#..#..#
.......
.......
#..#..#
.......
.......
#..#..#''', r'''..#....
....#..
.#....#
...#...
#....#.
..#....
....#..''', r'''#.###
.##.#
##.##
.#.#.
.##.#''', r'''#######
#######
#######
#######
#######
#######
#######'''
]
TEST_OUTPUT2 = [1, 1, 1, 1, 6, 6, 5, 196]

BIN = str.maketrans('#.', '10')

def process_data(d: list[str]):
    n, m = len(d), len(d[0])
    L = min(n, m)
    W = m + L
    G = int(''.join('0' * L + row.translate(BIN) for row in d[::-1]), 2)
    return L, W, G

@run_solver("Part 1", submit_result=True, benchmark=True, tests=[*zip(TEST_INPUTS1, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    L, W, G = data
    count = 0
    for k in range(1, L):
        S = G & (G >> k)
        count += (S & (S >> k * W)).bit_count()
    return count

@run_solver("Part 2", submit_result=True, benchmark=True, tests=[*zip(TEST_INPUTS2, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    data = process_data(d)
    L, W, G = data
    count = 0
    for a in range(L - 1):
        for b in range(1, L - a):
            S = G & (G >> (a * W + b))
            count += (S & (S >> (b * W - a))).bit_count()
    return count

if __name__ == '__main__':
    part1()
    part2()
