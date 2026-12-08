import sys
import re

from z3 import *


lines = open(sys.argv[1], "r", encoding="utf-8").read().strip().split("\n")

inst = []
locs = set()

for line in lines:
    if match := re.search(r"([A-Z]+) is at (\d+),(\d+)", line):
        loc, x, y = match.groups()
        locs.add(loc)
        inst.append((loc, ("at", int(x), int(y))))

    if match := re.search(r"([A-Z]+) is ([\+-]\d+),([\+-]\d+) from ([A-Z]+)", line):
        loc1, dx, dy, loc2 = match.groups()
        locs.update({loc1, loc2})
        inst.append((loc1, ("from", int(dx), int(dy), loc2)))

    if match := re.search(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        loc1, loc2, loc3 = match.groups()
        locs.update({loc1, loc2, loc3})
        inst.append((loc1, ("between", loc2, loc3)))


loc_pos = {}
def find_pos(inst_dict, loc):
    if loc not in loc_pos:
        if loc not in inst_dict:
            loc_pos[loc] = None

        else:
            match inst_dict[loc]:
                case ("at", x, y):
                    loc_pos[loc] = (x, y)

                case ("from", dx, dy, loc2):
                    if pos := find_pos(inst_dict, loc2):
                        x2, y2 = pos
                        loc_pos[loc] = x2+dx, y2+dy
                    else:
                        loc_pos[loc] = None

                case ("between", loc2, loc3):
                    if (pos2 := find_pos(inst_dict, loc2)) and (pos3 := find_pos(inst_dict, loc3)):
                        x2, y2 = pos2
                        x3, y3 = pos3
                        loc_pos[loc] = (x2+x3)//2, (y2+y3)//2
                    else:
                        loc_pos[loc] = None

    return loc_pos[loc]


x, y = find_pos(dict(inst), "SHOVEL")
print(f"SHOVEL at pos: {x},{y}")


def build_z3_system(locs, inst):
    var = {loc: (Real(f"x{loc}"), Real(f"y{loc}")) for loc in locs}
    s = Solver()

    for loc, ins in inst:
        match ins:
            case ("at", x, y):
                s.add(var[loc][0] == x, var[loc][1] == y)

            case ("from", dx, dy, loc2):
                s.add(var[loc][0] == var[loc2][0] + dx, var[loc][1] == var[loc2][1] + dy)

            case ("between", loc2, loc3):
                s.add(2*var[loc][0] == var[loc2][0] + var[loc3][0], 2*var[loc][1] == var[loc2][1] + var[loc3][1])

    return s, var


solver, var = build_z3_system(locs, inst)
if solver.check() == sat:
    model = solver.model()
    loc = input("Enter loc: ")
    x = model.eval(var[loc][0])
    y = model.eval(var[loc][1])
    print(f"{loc} is at {x},{y}")
else:
    print("No solution")

