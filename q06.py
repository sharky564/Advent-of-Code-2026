from utils import run_solver, dprint

TEST_INPUT = r'''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''
TEST_OUTPUT1 = 6
# TEST_OUTPUT2 = 0

def process_data(d: list[str]):
    graph = {}
    for row in d:
        u, vs = row.split('-')
        u = int(u)
        vs = list(map(int, vs.split(',')))
        graph[u] = graph.get(u, set()).union(vs)
        for v in vs:
            graph[v] = graph.get(v, set()).union([u])
    return graph

@run_solver("Part 1", submit_result=True, tests=[(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    queue = [i for i in data if len(data[i]) == 2]
    seen = dict(zip(queue, [2, 2, 2, 2]))
    max_v, max_seen = queue[0], 2
    for u in queue:
        for v in data[u]:
            if v not in seen:
                seen[v] = 1 + seen[u]
                if seen[v] > max_seen:
                    max_v = v
                    max_seen = seen[v]
                queue.append(v)
    return max_v




@run_solver("Part 2", submit_result=True, tests=[])
def part2(d: list[str]) -> int:
    data = process_data(d)
    coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    fake_coordinates = {}
    corners = [v for v in data if len(data[v]) == 2]
    corner1 = corners[0]
    def dist(a):
        d = {a: 0}
        queue = [a]
        for u in queue:
            for v in data[u]:
                if v not in d:
                    d[v] = d[u] + 1
                    queue.append(v)
        return d
    dists1 = dist(corner1)
    corner2 = sorted(corners, key=dists1.get)[1]
    dists2 = dist(corner2)
    for u in data:
        fake_coordinates[u] = ((dists1[u] - dists2[u] + dists1[corner2]) / 2, (dists1[u] + dists2[u] - dists1[corner2]) / 2)
    (i1, j1), (i2, j2), (i3, j3) = fake_coordinates[1], fake_coordinates[2], fake_coordinates[3]
    di2, dj2, di3, dj3 = i2 - i1, j2 - j1, i3 - i1, j3 - j1
    det = di2 * dj3 - di3 * dj2
    p1, p2, p3 = coordinates[1], coordinates[2], coordinates[3]
    d2 = [b - a for a, b in zip(p1, p2)]
    d3 = [b - a for a, b in zip(p1, p3)]
    u = [(x2 * dj3 - x3 * dj2) / det for x2, x3 in zip(d2, d3)]
    v = [(di2 * x3 - di3 * x2) / det for x2, x3 in zip(d2, d3)]
    origin = [p - i1 * a - j1 * b for p, a, b in zip(p1, u, v)]
    req_node = [o + fake_coordinates[2026][0] * x + fake_coordinates[2026][1] * y for o, x, y in zip(origin, u, v)]
    return f'{int(round(req_node[0]))},{int(round(req_node[1]))}'




if __name__ == '__main__':
    part1()
    part2()
