import sys
from collections import deque
from math import sqrt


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

