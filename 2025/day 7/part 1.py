with open("./advent of code/2025/day 7/input.txt") as f:
    INPUT = [list(i.removesuffix("\n").replace("S", "|")) for i in f.readlines()]

splits = 0

for row in range(1, len(INPUT)):
    for col, val in enumerate(INPUT[row]):
        
        if INPUT[row-1][col] == "|":
            # beam above
            if val == "^":
                # split
                splits += 1
                INPUT[row][col-1] = "|"
                INPUT[row][col+1] = "|"
            
            else:
                INPUT[row][col] = "|"

print(splits)