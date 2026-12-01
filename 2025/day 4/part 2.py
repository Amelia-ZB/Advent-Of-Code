with open("./advent of code/2025/day 4/input.txt") as f:
    INPUT = [list(i.strip()) for i in f.readlines()]

HEIGHT, WIDTH = len(INPUT), len(INPUT[0])

def num_neighbors(x: int, y: int) -> int:
    x_min = -1 if x > 0 else 0
    y_min = -1 if y > 0 else 0
    
    x_max = 1 if x < WIDTH-1 else 0
    y_max = 1 if y < HEIGHT-1 else 0
    
    neighbors = 0
    for dy in range(y_min, y_max+1):
        for dx in range(x_min, x_max+1):
            if INPUT[dy+y][dx+x] == "@":
                neighbors += 1
    
    return neighbors

total = 0
subtotal = None
while subtotal != 0:
    subtotal = 0
    
    for y in range(HEIGHT):
        for x in range(WIDTH):
            if INPUT[y][x] == "@" and num_neighbors(x, y) <= 4:
                subtotal += 1
                INPUT[y][x] = "x"
    
    total += subtotal

print(total)