grid = open("day3/input.txt").read().splitlines()
for i in range(len(grid)):
    grid[i] = list(grid[i])
count = 0
for size in range(1, len(grid)):
    for i in range(len(grid)-size):
        for j in range(len(grid[i])-size):
            for rotation in range(size):
                if grid[i][j+rotation] == grid[i+size-rotation][j] == grid[i+rotation][j+size] == grid[i+size][j+size-rotation] == "#":
                    count += 1
print(count)