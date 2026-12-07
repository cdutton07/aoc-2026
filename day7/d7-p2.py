import re
from z3 import Solver, Reals, sat

ins = set([line.strip() for line in open("day7/input.txt").readlines()])
s = Solver()
LOC = lambda name: Reals(f"{name}_x {name}_y")
for inst in ins:
    if m := re.match(r"(\w+) is at (\d+),(\d+)", inst):
        s.add(*(pt == int(val) for pt, val in zip(LOC(m.group(1)), [m.group(2), m.group(3)])))
    if m := re.match(r"(\w+) is ([\+\-]\d+),([\+\-]\d+) from (\w+)", inst):
        s.add(*(pt1 == pt2 + int(val) for pt1, pt2, val in zip(LOC(m.group(1)), LOC(m.group(4)), [m.group(2), m.group(3)])))
    if m := re.match(r"(\w+) is between (\w+) and (\w+)", inst):
        s.add(*(2 * pt1 == pt2 + pt3 for pt1, pt2, pt3 in zip(LOC(m.group(1)), LOC(m.group(2)), LOC(m.group(3)))))

if s.check() == sat:
    m = s.model()
    x,y = m[LOC("X")[0]],m[LOC("X")[1]]
    print(",".join(str(v.as_long()) for v in [x,y]))