import math

def readConnections():
    connections: dict[set[int]] = {}

    with open("input.txt", "r") as f:

        for connection in f.readlines():
            connection = connection.replace("\n", "").split("-")
            connection = int(connection[0]), [int(i) for i in connection[1].split(",")]
            connection = [(connection[0], i) for i in connection[1]]
            for i in connection:
                if i[0] not in connections:
                    connections.update({i[0]: set([i[1]])})
                else:
                    connections[i[0]].add(i[1])

                if i[1] not in connections:
                    connections.update({i[1]: set([i[0]])})
                else:
                    connections[i[1]].add(i[0])

    return connections

def getCorner(connections):
    for k, v in connections.items():
        if len(v) == 2:
            return k

connections = readConnections()
size = int(math.sqrt(len(connections)))

grid = [[None for _ in range(size)] for _ in range(size)]

grid[0][0] = getCorner(connections)
grid[0][1], grid[1][0] = list(connections[grid[0][0]])

for x in range(1, size):
    grid[1][x] = (connections[grid[0][x]] & connections[grid[1][x-1]] - {grid[0][x-1]}).pop()
    if x != size-1:
        grid[0][x+1] = (connections[grid[0][x]] - {grid[1][x], grid[0][x-1]}).pop()

for y in range(2, size):
    grid[y][0] = (connections[grid[y-1][0]] - {grid[y-2][0], grid[y-1][1]}).pop()

    for x in range(1, size-1):
        grid[y][x] = (connections[grid[y-1][x]] - {grid[y-2][x], grid[y-1][x+1], grid[y-1][x-1]}).pop()

    grid[y][size-1] = (connections[grid[y-1][size-1]] - {grid[y-2][size-1], grid[y-1][size-2]}).pop()

print(grid[size//2][size//2])