from utils import run_solver, dprint
import heapq
from math import prod

TEST_INPUT = r'''###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################'''
TEST_OUTPUT1 = 48384
TEST_OUTPUT2 = 11424

def process_data(d: list[str]):
    W = len(d[0]) + 1
    return '#' * W + ''.join(r + '#' for r in d) + '#' * W, W

def regions(d: list[str]):
    cur = []
    for line in d + ['']:
        if line.strip():
            cur.append(line)
        elif cur:
            yield cur
            cur = []

def setup(region: list[str]):
    grid, W = process_data(region)
    robots = tuple(u for u in range(len(grid)) if grid[u] == '@')
    shelters = [u for u in range(len(grid)) if grid[u] == 'S']
    dist = {s: 0 for s in shelters}
    queue = list(shelters)
    for u in queue:
        for v in (u - W, u + W, u - 1, u + 1):
            if grid[v] != '#' and v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    moves = [{u: u + dv if grid[u + dv] != '#' else u for u in dist} for dv in (-W, W, -1, 1)]
    return robots, dist, moves

def broadcast(region: list[str]) -> int:
    robots, dist, moves = setup(region)
    h = lambda st: max(dist[u] for u in st)
    best = {robots: 0}
    pq = [(h(robots), 0, robots)]
    while pq:
        f, g, st = heapq.heappop(pq)
        if f == g:
            return g
        if g > best[st]:
            continue
        for mv in moves:
            ns = tuple(mv[u] for u in st)
            if g + 1 < best.get(ns, float('inf')):
                best[ns] = g + 1
                heapq.heappush(pq, (g + 1 + h(ns), g + 1, ns))

@run_solver("Part 1", submit_result=True, tests=[(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    return prod(sum(dist[r] for r in robots) for robots, dist, _ in map(setup, regions(d)))

@run_solver("Part 2", submit_result=True, tests=[(TEST_INPUT, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    return prod(broadcast(r) for r in regions(d))

if __name__ == '__main__':
    part1()
    part2()
