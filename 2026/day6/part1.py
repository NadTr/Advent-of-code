from pathlib import Path
from collections import defaultdict
print("advent of code 2026 day 6")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()

connections = defaultdict(set)

for line in file:
    key, vals = line.split('-')
    key = int(key)
    vals = list(map(int, vals.split(',')))
    for val in vals:
        connections[key].add(val)
        connections[val].add(key)

def find_corner():
    global connections
    for k, v in connections.items():
        if len(v) == 2:
            return k
        
        
def find_diagonale(k, k1, k2):
    for key in connections[k1]:
        if key != k and key in connections[k2]:
            return key


def find_center(corner):
    k1, k2 = connections[corner]
    k = find_diagonale(corner, k1, k2)
    diag = {0: corner, 1: k}
    i = 2
    while len(connections[k]) > 2:
        keys  = {key for key in connections[k]}
        k1, k2 = keys - {k1, k2}
        k = find_diagonale(k, k1, k2)
        diag.update({i : k})
        i += 1
    return diag[len(diag)//2]


print("The ID of the light which is exactly in the middle of the grid is", find_center(find_corner()))
    