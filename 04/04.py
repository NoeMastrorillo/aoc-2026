import sys
from itertools import product, cycle


input = open(sys.argv[1], "r", encoding="utf-8").read().strip()
patterns = [list(line) for line in input.split("\n")]

colors = set("roygbv")


### BRUTE-FORCE VERSION ###

def question_mark_positions(pattern):
    return set(i for i, x in enumerate(pattern) if x == "?")


def matches(inst, pattern):
    return all(x == y or y == "?" for x, y in zip(cycle(inst), pattern))


def deduce_inst(pattern):
    length = len(pattern)

    for i in range(1, length+1):
        mark_pos = question_mark_positions(pattern[:i])
        n_marks = len(mark_pos)

        if n_marks == 0:
            inst = pattern[:i]
            if matches(inst, pattern):
                return inst
            continue

        candidates = product(colors, repeat=n_marks)
        for cand in candidates:
            inst = pattern[:i]
            for p, c in zip(mark_pos, cand):
                inst[p] = c
            if matches(inst, pattern):
                return inst

    assert False, "Error"


cost = sum(len(deduce_inst(pattern)) for pattern in patterns)
print(cost)


### SMART VERSION ###

def all_match(l):
    return all(x == y or x == "?" or y == "?" for x, y in zip(l, l[1:]))


def printing_cost(pattern):
    length = len(pattern)

    for l in range(1, length+1):
        chunks = [pattern[i:i+l] for i in range(0, length, l)]
        chunks[-1] = chunks[-1] + ["?"]*(l-len(chunks[-1]))

        if all(all_match([c[i] for c in chunks]) for i in range(l)):
            return l
    
    assert False, "Error"


big_pattern = [x for pattern in patterns for x in pattern]
print(printing_cost(big_pattern))

