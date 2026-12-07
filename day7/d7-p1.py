import re

ins = set([line.strip() for line in open("day7/input.txt").readlines()])
known = {}
while not "SHOVEL" in known:
    found = set()
    for inst in ins:
        if m := re.match(r"(\w+) is at (\d+),(\d+)", inst):
            known[m.group(1)] = (int(m.group(2)), int(m.group(3)))
            found.add(inst)
        if m := re.match(r"(\w+) is \+*(\-*\d+),\+*(\-*\d+) from (\w+)", inst):
            if m.group(4) in known:
                known[m.group(1)] = (known[m.group(4)][0] + int(m.group(2)), known[m.group(4)][1] + int(m.group(3)))
                found.add(inst)
                print(inst)
        if m := re.match(r"(\w+) is between (\w+) and (\w+)", inst):
            if m.group(2) in known and m.group(3) in known:
                x = (known[m.group(2)][0] + known[m.group(3)][0]) // 2
                y = (known[m.group(2)][1] + known[m.group(3)][1]) // 2
                known[m.group(1)] = (x, y)
                found.add(inst)
    ins -= found
print(known["SHOVEL"])
