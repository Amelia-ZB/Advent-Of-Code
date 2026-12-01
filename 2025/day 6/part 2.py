def product(x):
    p = 1
    for i in x:
        p*=i
    
    return p

with open("./advent of code/2025/day 6/input.txt") as f:
    INPUT = [i.removesuffix("\n") for i in f.readlines()]

def get_col(col: int) -> int:
    total = 0
    
    for row in range(len(INPUT) - 1):
        
        if INPUT[row][col] == " ":
            pass
        else:
            total *= 10
            total += int(INPUT[row][col])
    
    return total

# get gaps in bottom row (this is 1 greater than the width of inputs)
operators = [[None, None]]
current_len = 0
for i in INPUT[-1]:
    match i:
        case "*" | "+" as op:
            operators[-1][1] = current_len
            operators.append([op, None])
            
            current_len = 0
        case _:
            current_len += 1

operators[-1][1] = current_len+1
del operators[0]

total = 0

start = 0
for operator, width in operators:
    
    match operator:
        case "*":
            total += product(get_col(start+col) for col in range(width))
        
        case "+":
            total += sum(get_col(start+col) for col in range(width))
    
    start += width + 1
    
    

print(total)