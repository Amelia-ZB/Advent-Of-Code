with open("./advent of code/2025/day 3/input.txt") as f:
    INPUT = [tuple(int(j) for j in i[:-1]) for i in f.readlines()]

def get_max(x: tuple[int, ...], length: int = 12) -> str:
    if length == 1:
        return str(max(x))
        
    max_val = max(x[:-length+1])
    max_index = x.index(max_val)
    
    return str(max_val) + get_max(x[max_index+1:], length-1)

total = 0

for i in INPUT:
    total += int(get_max(i))

print(total)