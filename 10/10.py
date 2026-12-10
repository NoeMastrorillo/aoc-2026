import sys
from collections import deque
from itertools import count
from heapq import *


regions = [r.split("\n") for r in open(sys.argv[1], "r").read().strip().split("\n\n")]


def bfs(region, ri, rj):
    queue = deque()
    queue.append((ri, rj, 0))
    visited = {(ri, rj)}

    while queue:
        i, j, d = queue.popleft()

        if region[i][j] == "S":
            return d

        for ni, nj in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
            if (ni, nj) not in visited and region[ni][nj] != "#":
                queue.append((ni, nj, d+1))
                visited.add((ni, nj))

    assert False, "No path found"


def solve_one_by_one(region):
    h = len(region)
    w = len(region[0])
    robots = [(1, j) for j in range(w) if region[1][j] == "@"]
    dists = [bfs(region, ri, rj) for ri, rj in robots]
    return dists


def print_region(region):
    print("\n".join(region))


res = 1
for region in regions:
    print_region(region)
    dists = solve_one_by_one(region)
    print(dists, end="\n\n")
    res *= sum(dists)

print("Result part 1:", res, end="\n\n")


def dist_to_shelter(region, shelters, i, j):
    ind_before = -1
    for ind, (si, sj) in enumerate(shelters):
        if sj < j:
            ind_before = ind

    si, sj = shelters[ind_before+1]
    return abs(si-i) + abs(sj-j)


def astar(region, robots_start, shelters):
    queue = []
    counter = count()
    heappush(queue, (0, 0, next(counter), robots_start))
    visited = {robots_start}

    dists = {}
    for i in range(len(region)):
        for j in range(len(region[0])):
            if region[i][j] != "#":
                dists[(i,j)] = dist_to_shelter(regions, shelters, i, j)

    while queue:
        d, n, _, robots = heappop(queue)

        if robots == shelters:
            return n

        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_robots = tuple((ri+di, rj+dj) if region[ri+di][rj+dj] != "#" else (ri, rj) for ri, rj in robots)

            if new_robots not in visited:
                h = max(dists[r] for r in new_robots)
                heappush(queue, (n+1+h, n+1, next(counter), new_robots))
                visited.add(new_robots)

    assert False, "No path found"


def solve_all_at_one(region):
    h = len(region)
    w = len(region[0])
    robots = tuple((1, j) for j in range(w) if region[1][j] == "@")
    shelters = tuple((h-2, j) for j in range(w) if region[h-2][j] == "S")
    return astar(region, robots, shelters)


res_all = 1
for region in regions:
    print_region(region)
    dist = solve_all_at_one(region)
    print(dist, end="\n\n")
    res_all *= dist

print("Result part 2:", res_all)

