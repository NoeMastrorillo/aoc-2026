import sys


input = open(sys.argv[1], "r", encoding="utf-8").read().strip()
grid = input.split("\n")

tree_dict = {}
for i, row in enumerate(grid):
    for j, cell in enumerate(row):
        if cell == "#":
            if i not in tree_dict:
                tree_dict[i] = []
            tree_dict[i].append(j)

def count_squares(tree_dict):
    n_squares = 0
    for r in tree_dict:
        for j, c1 in enumerate(tree_dict[r]):
            for c2 in tree_dict[r][j+1:]:
                side = c2-c1
                if r+side in tree_dict and c1 in tree_dict[r+side] and c2 in tree_dict[r+side]:
                    n_squares += 1
    return n_squares

print(count_squares(tree_dict))


tree_list = []
for r in tree_dict:
    for c in tree_dict[r]:
        tree_list.append((r,c))

def count_squares_rot(tree_list):
    n_squares_rot = 0
    for i, (r1,c1) in enumerate(tree_list):
        for (r2,c2) in tree_list[i+1:]:
            if c2 <= c1:
                continue
            dr = r2-r1
            dc = c2-c1
            r3, c3 = r2+dc, c2-dr
            r4, c4 = r3-dr, c3-dc
            if (r3,c3) in tree_list and (r4,c4) in tree_list:
                n_squares_rot += 1
    return n_squares_rot

print(count_squares_rot(tree_list))

