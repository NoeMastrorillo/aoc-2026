import sys
from collections import deque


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
    robots = [(i, j) for i in range(h) for j in range(w) if region[i][j] == "@"]
    dists = [bfs(region, ri, rj) for ri, rj in robots]
    return dists


def print_region(region):
    print("\n".join(region))


res = 1
for region in regions:
    print_region(region)
    dists = solve_one_by_one(region)
    print(dists)
    res *= sum(dists)

print(res)


def bfs_n_dim(region, robots_start):
    queue = deque()
    queue.append((robots_start, 0, ""))
    visited = {robots_start}

    while queue:
        robots, d, inst = queue.popleft()

        if all(region[ri][rj] == "S" for ri, rj in robots):
            return d

        for ins, di, dj in [("U", -1, 0), ("D", 1, 0), ("L", 0, -1), ("R", 0, 1)]:
            new_robots = tuple((ri+di, rj+dj) if region[ri+di][rj+dj] != "#" else (ri, rj) for ri, rj in robots)
            if new_robots not in visited:
                queue.append((new_robots, d+1, inst+ins))
                visited.add(new_robots)

    assert False, "No path found"


def solve_all_at_one(region):
    h = len(region)
    w = len(region[0])
    robots = tuple((i, j) for i in range(h) for j in range(w) if region[i][j] == "@")
    return bfs_n_dim(region, robots)


res_all = 1
for region in regions:
    print_region(region)
    dist = solve_all_at_one(region)
    print(dist)
    res_all *= dist

print(res_all)

