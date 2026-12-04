from math import ceil

CHARS = "roygbv"

def intersect (p1, p2):
    result = ""
    for c1, c2 in zip(p1, p2):
        if c1 == "?" and c2 == "?":
            result += "?"
        elif c1 == "?":
            result += c2
        elif c2 == "?":
            result += c1
        elif c1 == c2:
            result += c1
        else:
            return None

    return result

def chunkify(string, length):
    while len(string) > length:
        yield string[:length]
        string = string[length:]

    while len(string) < length:
        string += "?"
    yield string

def run(data):
    for i in range(16, len(data)):
        program = "?"*i
        for chunk in chunkify(data, i):
            program2 = intersect(program, chunk)
            if program2 is None:
                program = "x"*i
            else:
                program = program2

        if program != "x"*i:
            return program

with open("input.txt", "r") as f:
    total = 0

    data = ("".join(f.readlines())).replace("\n", "")

    print(len(run(data)))

