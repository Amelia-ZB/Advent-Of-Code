with open("./advent of code/2025/day 7/input.txt") as f:
    INPUT = [list(i.removesuffix("\n")) for i in f.readlines()]
for row_i, row in enumerate(INPUT):
    for col_i, val in enumerate(row):
        match val:
            case ".":
                INPUT[row_i][col_i] = 0
            case "S":
                INPUT[row_i][col_i] = 1

for row in range(1, len(INPUT)):
    for col, val in enumerate(INPUT[row]):
        
        if INPUT[row-1][col] != "^" and INPUT[row-1][col] > 0:
            # not a splitter and > 1 way to get there
            options = INPUT[row-1][col]
            if val == "^":
                # split beam
                INPUT[row][col-1] += options
                INPUT[row][col+1] += options
            
            else:
                # no change to number of options
                INPUT[row][col] += options

print(sum(i for i in INPUT[-1]))