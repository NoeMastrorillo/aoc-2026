import sys
from collections import Counter

input = open(sys.argv[1], "r", encoding="utf-8").read().strip()
ids = [int(x) for x in input.split("\n")]
sorted_ids = [x[0] for x in Counter(ids).most_common()]

a, b, c = sorted_ids[:3]
print(a*b*c)

x, y, z = sorted_ids[-3:]
print(x*y*z)

