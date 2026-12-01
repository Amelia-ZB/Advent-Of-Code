with open("./advent of code/2025/day 5/ranges.txt") as f:
    RANGES = [i.strip().split("-") for i in f.readlines()]
    RANGES = [(int(i[0]), int(i[1])) for i in RANGES]

for _ in range(len(RANGES)):
    for i, (start, end) in enumerate(RANGES):
        for j, r in enumerate(RANGES):
            if i != j:
                
                if r[0] <= start <= r[1]:
                    # start is in another range
                    start = r[0]
                    RANGES[i] = start, RANGES[i][1]
                    
                if r[0] <= end <= r[1]:
                    # end is in another range
                    end = r[1]
                    RANGES[i] = RANGES[i][0], end
    
    RANGES = list(set(RANGES))

total = 0

for start, end in RANGES:
    total += end - start + 1

print(total)