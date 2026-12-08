seed, start, length = [x.split(": ")[1] for x in open("day8/input.txt").read().splitlines()]
start = int(start) -1 + 100000000000000 # -1 to zero index
length = int(length)
X = lambda pt: int((-1 + (1 + 8*(pt-len(seed)))**0.5)/2-1e-10)+1 # n such that sum of first n ints > pt-len(seed)
Y = lambda n: int(n*(n+1)/2) # sum of first n ints
pwd = ""
for i in range(start, start + length):
    while i >= len(seed): # Search down indexes till we find one in the seed
        x = X(i+1) # i+1 since first n ints is 1 indexed
        k = i-Y(x-1)-len(seed) # k is the relative index of the char added in the step
        i = 2 * x - 2 - k # new i is the source index of the prev i
    pwd += seed[i]
print(pwd)
