seed, start, length = [x.split(": ")[1] for x in open("day8/input.txt").read().splitlines()]
i = 1
while len(seed) < int(start) + int(length): # compute full string to sufficient size
    seed += seed[i-1:i+i-1][::-1]
    i += 1
print(seed[int(start)-1:int(start) + int(length)-1]) # slice password out of string