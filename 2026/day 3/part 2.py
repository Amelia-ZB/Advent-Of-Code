

with open("input.txt", "r") as f:
    grid = [[c == '#' for c in row if c != '\n'] for row in f.readlines()]
    width = len(grid)
    height = len(grid[0])

    count = 0

    for y in range(width):
        for x in range(height):
            for i in range(1, min(width-x, height-y)):
                for j in range(i):
                    if grid[y][x+j] and grid[y+j][x+i] and grid[y+i-j][x] and grid[y+i][x+i-j]:
                        count += 1

    print(count)