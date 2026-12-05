grid = open("day3/input.txt").read().splitlines()
for i in range(len(grid)):
    grid[i] = list(grid[i])
count = 0
for size in range(1, len(grid)):
    for i in range(len(grid)-size):
        for j in range(len(grid[i])-size):
            if grid[i][j] == grid[i+size][j] == grid[i][j+size] == grid[i+size][j+size] == "#":
                count += 1
print(count)