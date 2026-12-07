import sys
from math import sqrt
from collections import deque


input = open(sys.argv[1], "r", encoding="utf-8").read().strip()

nodes = set()
edges = set()
for line in input.split("\n"):
    x, ys = line.split("-")
    x = int(x)
    nodes.add(x)
    for y in ys.split(","):
        y = int(y)
        nodes.add(y)
        edges.add((int(x), int(y)))

n = len(nodes)
w = int(sqrt(n))
print(f"{n} nodes, {w}*{w} grid")


graph = {x: set() for x in nodes}
for x, y in edges:
    graph[x].add(y)
    graph[y].add(x)

corners = set(x for x, ys in graph.items() if len(ys) == 2)
print(f"corners: {corners}")


def bfs(graph, x):
    queue = deque()
    queue.append(x)
    distances = {x: 0}

    while queue:
        y = queue.popleft()
        for z in graph[y]:
            if z not in distances:
                distances[z] = distances[y]+1
                queue.append(z)

    return distances


center_cand = nodes.copy()
for c in corners:
    dist = bfs(graph, c)
    center_cand &= {x for x, d in dist.items() if d == w-1}

center = list(center_cand)[0]
print(f"center node: {center}")


input_part2 = open(sys.argv[2], "r", encoding="utf-8").read().strip()
node_to_find, x1, y1, x2, y2, x3, y3 = [int(x) for x in input_part2.split()]
anchors = {1: (x1, y1), 2: (x2, y2), 3: (x3, y3)}


def graph_to_grid(graph, corners):
    w = int(sqrt(len(graph)))
    corners = list(corners)
    c1, c2 = corners[0], None
    dist_c1 = bfs(graph, c1)
    for c in corners[1:]:
        if dist_c1[c] == w-1:
            c2 = c
            break
    dist_c2 = bfs(graph, c2)

    grid = [[None]*w for _ in range(w)]
    grid[0][0] = c1
    grid[0][w-1] = c2

    grid = {c1: (0,0), c2: (w-1,0)}

    for i in nodes:
        d1 = dist_c1[i]
        d2 = dist_c2[i]
        x = (d1-d2+w-1)//2
        y = (d1+d2-w+1)//2
        grid[i] = (x,y)

    return grid


def test_grid(grid, anchors):
    i, (xi, yi) = next(iter(anchors.items()))
    xgi, ygi = grid[i]
    dx, dy = xi-xgi, yi-ygi
    for j, (xj, yj) in anchors.items():
        xgj, ygj = grid[j]
        if xgj+dx != xj or ygj + dy != yj:
            return False, None, None
    return True, dx, dy


def rotate_grid(grid):
    w = int(sqrt(len(grid)))
    new_grid = {}
    for i, (x, y) in grid.items():
        new_grid[i] = (w-1-y, x)
    return new_grid


def symmetry_grid(grid):
    w = int(sqrt(len(grid)))
    new_grid = {}
    for i, (x, y) in grid.items():
        new_grid[i] = (w-1-x, y)
    return new_grid


grid = graph_to_grid(graph, corners)

for _ in range(2):
    for _ in range(4):
        found, dx, dy = test_grid(grid, anchors)
        if found:
            x, y = grid[node_to_find]
            tx, ty = x+dx, y+dy
            print(f"node {node_to_find} position: {tx},{ty}")
            break
        grid = rotate_grid(grid)
    if found:
        break
    grid = symmetry_grid(grid)

