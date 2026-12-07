import sys
import re


input = open(sys.argv[1], "r", encoding="utf-8").read().strip()

def parse_inst(line):
    if match := re.search(r"([A-Z]+) is at (\d+),(\d+)", line):
        loc, x, y = match.groups()
        return loc, ("at", int(x), int(y))
    if match := re.search(r"([A-Z]+) is ([\+-]\d+),([\+-]\d+) from ([A-Z]+)", line):
        loc1, dx, dy, loc2 = match.groups()
        return loc1, ("from", int(dx), int(dy), loc2)
    if match := re.search(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        loc1, loc2, loc3 = match.groups()
        return loc1, ("between", loc2, loc3)

inst = dict(parse_inst(line) for line in input.split("\n"))


locs = {}

def find_pos(inst, loc):
    if loc not in locs:
        if loc not in inst:
            locs[loc] = None

        else:
            match inst[loc]:
                case ("at", x, y):
                    locs[loc] = (x, y)

                case ("from", dx, dy, loc2):
                    if pos := find_pos(inst, loc2):
                        x2, y2 = pos
                        locs[loc] = x2+dx, y2+dy
                    else:
                        locs[loc] = None

                case ("between", loc2, loc3):
                    if (pos2 := find_pos(inst, loc2)) and (pos3 := find_pos(inst, loc3)):
                        x2, y2 = pos2
                        x3, y3 = pos3
                        locs[loc] = (x2+x3)//2, (y2+y3)//2
                    else:
                        locs[loc] = None

    return locs[loc]


x, y = find_pos(inst, "SHOVEL")
print(f"SHOVEL at pos: {x},{y}")

