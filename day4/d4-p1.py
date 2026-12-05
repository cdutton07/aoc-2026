
codes = open("day4/input.txt", "r").read().split('\n')
sum = 0
for code in codes:
    req = {}
    for i,char in enumerate(code):
        if char=="?":
            continue
        req[i] = char
    for mod in range(1,len(code)+1):
        assigned = {}
        for i,char in req.items():
            m = i % mod
            if assigned.get(m) is None:
                assigned[m] = char
            else:
                if assigned[m] != char:
                    break
        else:
            sum += mod
            break
print(sum)