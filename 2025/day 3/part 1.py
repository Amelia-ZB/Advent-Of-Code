with open("./advent of code/2025/day 3/input.txt") as f:
    INPUT = [tuple(int(j) for j in i[:-1]) for i in f.readlines()]

total = 0

for i in INPUT:
    if max(i) in i[:-1]:
        # max value is not at the end
        index = i.index(max(i))
        
        total += max(i)*10 + max(i[index+1:])
        
    else:
        total += max(i[:-1])*10 + max(i)

print(total)