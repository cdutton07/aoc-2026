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
corner = [key for key in graph if len(graph[key]) == 2][0]
left, right = graph[corner]
side = int(len(graph) ** 0.5)
for i in range(int(side/2)):
    corner = int(((graph[left] & graph[right]) - {corner}).pop())
    left,right = graph[corner] - {left, right}
print(corner)