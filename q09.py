from utils import run_solver, dprint

TEST_INPUT = [r'''...#..
......
F...F.
L..7..
......
...#..''', r'''F-7
|#|
L-J''', r'''..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........''']
TEST_OUTPUT1 = [290521, 50104, 1853455]
TEST_OUTPUT2 = [662985, 50104, 2663193]

PIPES = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
TO_PIPE = {v: k for k, v in PIPES.items()}
OPP = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
VALUE = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


def process_data(d: list[str]):
    W = len(d[0]) + 1
    return '#' * W + ''.join(r + '#' for r in d) + '#' * W, W


def score(g, W):
    return sum((p // W + 1000 * (p % W)) * VALUE[c] for p, c in enumerate(g) if c in VALUE)


@run_solver("Part 1", submit_result=True, tests=[*zip(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    g, W = data
    g = list(g)
    todo = [p for p, c in enumerate(g) if c == '.']
    while todo:
        p = todo.pop()
        if g[p] != '.':
            continue
        possible = forced = ''
        for k, q in zip('UDLR', (p - W, p + W, p - 1, p + 1)):
            if OPP[k] in PIPES.get(g[q], ''):
                possible += k
                forced += k
            elif g[q] == '.':
                possible += k
        dirs = forced if len(forced) == 2 else possible if len(possible) == 2 else ''
        if dirs:
            g[p] = TO_PIPE[dirs]
            todo += (p - W, p + W, p - 1, p + 1)
    return score(g, W)


@run_solver("Part 2", submit_result=True, tests=[*zip(TEST_INPUT, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    data = process_data(d)
    g, W = data
    cells = [p for p, c in enumerate(g) if c != '#']
    N = len(cells)
    inc = {p: (('U', p - W, 2 * (p - W) + 1), ('D', p + W, 2 * p + 1), ('L', p - 1, 2 * p - 2), ('R', p + 1, 2 * p)) for p in cells}
    st = [0] * (2 * len(g))
    unk = [0] * len(g)
    deg = [0] * len(g)
    end = list(range(len(g)))
    size = [1] * len(g)
    todo = []
    for p in cells:
        dirs = PIPES.get(g[p], '')
        for k, q, e in inc[p]:
            if g[q] == '#':
                st[e] = -1
            else:
                unk[p] += 1
                if k in dirs:
                    todo.append((e, p, q, 1))
    todo += [(e, p, q, 1) for p in cells if unk[p] == 2 for _, q, e in inc[p] if st[e] == 0]
    while todo:
        e, p, q, v = todo.pop()
        if st[e]:
            continue
        st[e] = v
        unk[p] -= 1
        unk[q] -= 1
        if v == 1:
            deg[p] += 1
            deg[q] += 1
            a, b = end[p], end[q]
            if a != q:
                s = size[p] + size[q]
                end[a], end[b] = b, a
                size[a] = size[b] = s
                if 2 < s < N and abs(a - b) in (1, W):
                    todo.append((2 * min(a, b) + (abs(a - b) != 1), a, b, -1))
        for c in (p, q):
            y, u = deg[c], unk[c]
            if u and (y == 2 or y + u == 2):
                todo += [(f, c, r, 1 if y < 2 else -1) for _, r, f in inc[c] if st[f] == 0]
    g = list(g)
    for c in cells:
        if g[c] == '.':
            g[c] = TO_PIPE[''.join([k for k, _, f in inc[c] if st[f] == 1])]
    return score(g, W)


if __name__ == '__main__':
    part1()
    part2()