import re

instrs = open("day5/input.txt").read().replace('[', '').replace(']', '').split(" ")
nums = set()

def exec(instr, num):
    if instr == "bksp":
        num = int(num / 10)
    elif instr == "oct":
        num = int(oct(num)[2:])
    elif re.search(r"(\d)->(\d)", instr):
        num = int(str(num).replace(instr[0], instr[3]))
    elif re.search(r"\*(\d)", instr):
        num *= int(instr[1])
    elif re.search(r"/(\d)", instr):
        num = int(num / int(instr[1]))
    elif re.search(r"(\d)", instr):
        num = num * 10 + int(instr)
    return num

reached = set()
running = [0]
while len(running) > 0:
    num = running.pop()
    for instr in instrs:
        new_num = exec(instr, num)
        if new_num > 9999:
            continue
        if new_num not in reached:
            reached.add(new_num)
            running.append(new_num)
print(sum(reached))