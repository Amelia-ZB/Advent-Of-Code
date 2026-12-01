with open("./advent of code/2025/day 1/input.txt") as f:
    instructions = [((1 if i[0] == "R" else -1) * int(i[1:-1])) for i in f.readlines()]

    current = 50
    times_at_0 = 0
    
    for i in instructions:
        if i + current > 0:
            times_at_0 += (i + current) // 100
        elif i + current < 0:
            times_at_0 += -(i + current) // 100
            if current != 0:
                times_at_0 += 1
        else:
            times_at_0 += 1
            
        current += i
        current %= 100
    
    print(times_at_0)