import sys


lines = open(sys.argv[1], "r").read().strip().split("\n")
grid = [list(line) for line in lines]


def print_grid(grid):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            print(grid[i][j], end="")
        print()


def neighbors_status(grid, i, j):
    """ True: connected
        False: blocked
        None: free
    """
    h = len(grid)
    w = len(grid[0])

    t, r, b, l = None, None, None, None

    if i == 0 or grid[i-1][j] in "#-LJ": t = False
    if i > 0 and grid[i-1][j] in "|F7": t = True

    if j == w-1 or grid[i][j+1] in "#|FL": r = False
    if j < w-1 and grid[i][j+1] in "-J7": r = True

    if i == h-1 or grid[i+1][j] in "#-F7": b = False
    if i < h-1 and grid[i+1][j] in "|LJ": b = True

    if j == 0 or grid[i][j-1] in "#|7J": l = False
    if j > 0 and grid[i][j-1] in "-FL": l = True

    return t, r, b, l


def complete_once(grid):
    h = len(grid)
    w = len(grid[0])
    changed = False

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '.':
                rep = '.'

                match neighbors_status(grid, i, j):
                    case (_, _, True, True) | (False, False, _, _):
                        rep = "7"
                    case (_, True, _, True) | (False, _, False, _):
                        rep = "-"
                    case (_, True, True, _) | (False, _, _, False):
                        rep = "F"
                    case (True, _, _, True) | (_, False, False, _):
                        rep = "J"
                    case (True, _, True, _) | (_, False, _, False):
                        rep = "|"
                    case (True, True, _, _) | (_, _, False, False):
                        rep = "L"

                if rep != '.':
                    grid[i][j] = rep
                    changed = True

    return changed


costs = {
    "#": 0, ".": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def print_cost(grid):
    return sum(costs[grid[i][j]]*(1+i+j*1000) for i in range(len(grid)) for j in range(len(grid[0])))


print_grid(grid)
print()
while complete_once(grid):
    print_grid(grid)
    print()

print(print_cost(grid))


