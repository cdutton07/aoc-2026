# Parse Graph
man = open("day6/input.txt", "r").read().split('\n')
graph = {}
for instr in man:
    num = int(instr.split("-")[0])
    if num not in graph:
        graph[num] = set()
    others = instr.split("-")[1].split(",")
    for other in others:
        graph[num].add(int(other))
        if int(other) not in graph:
            graph[int(other)] = set()
        graph[int(other)].add(num)

# BFS for grid distance
def bfs(start, end):
    queue = [(start, 0)]
    visited = set()
    while len(queue) > 0:
        node, dist = queue.pop(0)
        if node == end:
            return dist
        if node in visited:
            continue
        visited.add(node)
        for neighbor in graph[node]:
            queue.append((neighbor, dist + 1))
    return -1

# Grid distance between two points
def dist(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

# Find all coord posibilities for a given node given known nodes
def coords(node, known = []):
    if known:
        known = [(val[0][0], val[0][1], bfs(val[1], node)) for val in known]
    else:
        known = [
            (47, 30, bfs(1, node)),
            (29, 59, bfs(2, node)),
            (56, 35, bfs(3, node))
        ]

    known = sorted(known, key=lambda x: x[2]) # Finds closest known point
    cords = []
    for dx in range(-known[0][2], known[0][2]+1): # Iterates over all possible points the known distance away
        dy = known[0][2] - abs(dx)
        for dy in [-dy, dy]:
            x,y = known[0][0] + dx, known[0][1] + dy
            for cord in known[1:]: # Checks the distance with every other known point
                if dist((x, y), (cord[0], cord[1])) != cord[2]:
                    break
            else: # If all distances match, add to possible coords
                cords.append((x, y)) 
    return cords

# Find corners by edge count and generate posible coords for each
corners = [key for key in graph if len(graph[key]) == 2]
corner_coords = [coords(key) for key in graph if len(graph[key]) == 2]
side = int(len(graph) ** 0.5)-1
valid_dists = {side, 2*side}

# Brute force all possible corner combinations to find the valid one
for c1 in corner_coords[0]:
    for c2 in corner_coords[1]:
        for c3 in corner_coords[2]:
            for c4 in corner_coords[3]:
                if {dist(c1, c2), dist(c1, c3), dist(c1, c4), dist(c2, c3), dist(c2, c4), dist(c3, c4)} == valid_dists:
                    corners = [(c1, corners[0]), (c2, corners[1]), (c3, corners[2]), (c4, corners[3])]
                    break

# Given 4 corners, brute force light 2026. With 4 corners its guranteed to find a unique solution
point2026 = coords(2026, corners)[0]
print(point2026[0],point2026[1], sep=",")