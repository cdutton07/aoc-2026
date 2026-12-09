costs = {'.': 0, '#': 0, 'J': 13, 'L': 11, 'F': 5, '7': 7, '|': 2, '-': 3}
lookup = [0, 0, 0, '7', 0, '-', 'F', 0, 0, 'J', '|', 0, 'L', 0, 0, 0, 0] # Bit encoding MSB->NESW<-LSB

board = [list(row) for row in open("day9/input.txt").read().strip().splitlines()]

def get_possible(board, y, x):
    out = 0
    if y > 0 and board[y-1][x] in ['F', '7', '|']:
        out |= 1 << 3
    if x < len(board[0])-1 and board[y][x+1] in ['J', '7', '-']:
        out |= 1 << 2
    if y < len(board)-1 and board[y+1][x] in ['L', 'J', '|']:
        out |= 1 << 1
    if x > 0 and board[y][x-1] in ['L', 'F', '-']:
        out |= 1 << 0
    if out.bit_count() != 2: # Not forced
        if y > 0 and (not out & (1 << 3)) and board[y-1][x] == '.':
            out |= 1 << 3
        if x < len(board[0])-1 and (not out & (1 << 2)) and board[y][x+1] == '.':
            out |= 1 << 2
        if y < len(board)-1 and (not out & (1 << 1)) and board[y+1][x] == '.':
            out |= 1 << 1
        if x > 0 and (not out & (1 << 0)) and board[y][x-1] == '.':
            out |= 1 << 0
    return out

updt = True
while updt:
    updt = False
    for y in range(len(board)):
        for x in range(len(board[0])):
            if board[y][x] != '.':
                continue
            poss = lookup[get_possible(board, y, x)]
            if poss != 0:
                board[y][x] = poss
                updt = True
cost = 0
for y in range(len(board)):
    for x in range(len(board[0])):
        cost += costs[board[y][x]] * (y + 1 + 1000 * x)
print(cost)