import sys
import re


lines = open(sys.argv[1], "r").read().strip().split("\n")

acc = 2026
for line in lines:
    instr = line[6:]
    if "if" in instr:
        instr += " else acc"
    acc = eval(instr)
print(acc)


def parse_op(op):
    if match := re.search(r"acc \+ (-?\d+)", op):
        val = int(match.group(1))
        return (lambda x: x + val, lambda y: y - val)

    if match := re.search(r"(-?\d+) - acc", op):
        val = int(match.group(1))
        return (lambda x: val - x, lambda y: val - y)

    raise ValueError(f"Bad operation: {op}")


def parse_cond(cond):
    if match := re.search(r"acc ([><]) (-?\d+)", cond):
        comp = match.group(1)
        val = int(match.group(2))

        if comp == ">":
            return lambda x: x > val
        else:
            return lambda x: x < val

    raise ValueError(f"Bad condition: {cond}")


def parse_instr(line):
    line = line[6:]

    if "if" in line:
        op, cond = line.split(" if ")
        op, op_inv = parse_op(op)
        cond = parse_cond(cond)
    else:
        op, op_inv = parse_op(line)
        cond = lambda x: True

    return op, op_inv, cond



def backtrack(op_inv, cond, ids):
    new_ids = set()

    for id in ids:
        new_id = op_inv(id)
        if cond(new_id):
            new_ids.add(new_id)
        if not cond(id):
            new_ids.add(id)

    return new_ids


ids = {2026}
for line in lines[::-1]:
    _, op_inv, cond = parse_instr(line)
    ids = backtrack(op_inv, cond, ids)
    print(line)
    print(len(ids))

