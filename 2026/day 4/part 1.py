from math import ceil

CHARS = "roygbv"

def get (n):
    if n == 0:
        yield ""
        return

    for i in get(n-1):
        for c in CHARS:
            yield i + c

def test (p, l):
    p *= ceil(len(l) / len(p))
    correct = True
    for i in range(len(l)):
        if l[i] != "?" and l[i] != p[i]:
            correct = False

    return correct

def get_shortest (line):
    for i in range(1, len(line)+1):
        for program in get(i):
            if test(program, line):
                return program

with open("input.txt", "r") as f:
    total = 0

    for line in f.readlines():
        line = line.strip()
        print(f"{line}...")
        total += len(get_shortest(line))

    print(total)