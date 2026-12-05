prog = open("day2/input.txt", "r").read()
let = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
count = [0]*6
for wp in prog:
    count[let[wp]] += 1
dist = 0
gap = 5
for i in [0, 5, 4, 3, 2, 1]:
    if count[i] == 0:
        gap -= 1
        continue
    dist += 6 * count[i]
    if i != 0:
        dist += gap - 6
        gap = 5
print(dist)