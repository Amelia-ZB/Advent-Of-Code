with open("./advent of code/2025/day 5/ranges.txt") as f:
    RANGES = [i.strip().split("-") for i in f.readlines()]
    RANGES = [(int(i[0]), int(i[1])) for i in RANGES]

with open("./advent of code/2025/day 5/ids.txt") as f:
    IDS = [int(i.strip()) for i in f.readlines()]

total = 0

for id in IDS:
    for r in RANGES:
        if r[0] <= id <= r[1]:
            # within range
            total += 1
            break

print(total)