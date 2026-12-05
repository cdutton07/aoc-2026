prog = open("day2/input.txt", "r").read()
let = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
curr = "r"
dist = 0
for next in prog:
    if next == curr:
        dist += 6
    else:
        dist += (let[next] - let[curr]) % 6
    curr = next
print(dist)