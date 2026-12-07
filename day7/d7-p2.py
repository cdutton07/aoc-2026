import re
from z3 import Solver, Reals, sat

ins = set([line.strip() for line in open("day7/input.txt").readlines()])
s = Solver()
LOC = lambda m, g: Reals(f"{m.group(g)}_x {m.group(g)}_y")
for inst in ins:
    if m := re.match(r"(\w+) is at (\d+,\d+)", inst):
        s.add(*(pt == int(val) for pt, val in zip(LOC(m, 1), m.group(2).split(','))))
    if m := re.match(r"(\w+) is ([\+\-]\d+,[\+\-]\d+) from (\w+)", inst):
        s.add(*(pt1 == pt2 + int(val) for pt1, pt2, val in zip(LOC(m, 1), LOC(m, 3), m.group(2).split(','))))
    if m := re.match(r"(\w+) is between (\w+) and (\w+)", inst):
        s.add(*(2 * pt1 == pt2 + pt3 for pt1, pt2, pt3 in zip(LOC(m, 1), LOC(m, 2), LOC(m, 3))))

if s.check() == sat:
    m = s.model()
    X,Y = Reals("X_x X_y")
    print(",".join([str(m[n]) for n in (X,Y)]))