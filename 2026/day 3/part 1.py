

with open("input.txt", "r") as f:
    grid = [[c == '#' for c in row if c != '\n'] for row in f.readlines()]
    width = len(grid)
    height = len(grid[0])

    count = 0

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell:
                for i in range(1, min(width-x, height-y)):
                    if grid[y+i][x] and grid[y][x+i] and grid[y+i][x+i]:
                        count += 1

    print(count)