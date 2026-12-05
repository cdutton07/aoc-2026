import re

instrs = open("day5/input.txt").read().replace('[', '').replace(']', '').split(" ")
display = int(0)
nums = set()

def exec(instr):
    global display
    if instr == "bksp":
        display = int(display / 10)
    elif instr == "oct":
        display = int(oct(display)[2:])
    elif re.search(r"(\d)->(\d)", instr):
        display = int(str(display).replace(instr[0], instr[3]))
    elif re.search(r"\*(\d)", instr):
        display *= int(instr[1])
    elif re.search(r"/(\d)", instr):
        display = int(display / int(instr[1]))
    elif re.search(r"(\d)", instr):
        display = display * 10 + int(instr)

for instr1 in instrs:
    for instr2 in instrs:
        for instr3 in instrs:
            display = 0
            exec(instr1)
            exec(instr2)
            exec(instr3)
            nums.add(display)
sum = 0
for num in nums:
    sum += num
print(sum)