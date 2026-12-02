import sys
from itertools import count, chain
from collections import Counter


input = open(sys.argv[1], "r", encoding="utf-8").read().strip()

colors = dict(zip("roygbv", count()))
n_colors = len(colors)
program = [colors[x] for x in input]


def distance(program):
    pos = 0
    dist = 0
    for x in program:
        if x > pos:
            dist += x-pos
        else:
            dist += n_colors-pos+x
        pos = x
    return dist

print(distance(program))


def rearrange(program):
    instr = Counter(program)
    new_program = []
    pos = 0
    while instr:
        for i in chain(range(pos, -1, -1), range(n_colors, pos, -1)):
            if instr[i]:
                new_program.append(i)
                pos = i
                instr[i] -= 1
                if instr[i] == 0:
                    del instr[i]
                break
    return new_program

new_program = rearrange(program)
print(distance(new_program))
