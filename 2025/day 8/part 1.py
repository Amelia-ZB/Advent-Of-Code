from dataclasses import dataclass
from math import sqrt
import itertools, operator

@dataclass
class Point:
    x: int = 0
    y: int = 0
    z: int = 0
    
    @property
    def length(self):
        return sqrt(self.x**2 + self.y**2 + self.z**2)
    
    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y, self.z - other.z)
    
    def __hash__(self):
        return (self.x, self.y, self.z).__hash__()
    
    def __iter__(self):
        yield self.x
        yield self.y
        yield self.z

with open("./advent of code/2025/day 8/input.txt") as f:
    INPUT = [(int(j) for j in i.removesuffix("\n").split(",")) for i in f.readlines()]
    INPUT = {Point(next(i), next(i), next(i)) for i in INPUT}

# find 10 | 1000 shortest edges
# find the 3 largest networks (by number of edges)
# multiply their sizes together

distances: dict[tuple[Point, Point], float] = {}
max_length = 0

for p1, p2 in itertools.combinations(INPUT, 2):
    distances.update({(p1, p2): (p1 - p2).length})

circuits: dict[Point, int] = {p: i for i, p in enumerate(INPUT)}

n = 0

for (p1, p2), distance in sorted(distances.items(), key=operator.itemgetter(1)):
    if circuits[p1] != circuits[p2]:
        # not in same circuit

        circuits[p1] = circuits[p2]
        n += 1
    
    if n == 1000:
        break
