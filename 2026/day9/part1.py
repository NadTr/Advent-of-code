from pathlib import Path
print("advent of code 2026 day 9")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()
    file = [list(line) for line in file]

connections = {
    '|' : {(-1, 0),(1, 0)},
    '-' : {(0, -1),(0, 1)},
    'F' : {(1, 0),(0, 1)},
    '7' : {(1, 0),(0, -1)},
    'L' : {(-1, 0),(0, 1)},
    'J' : {(-1, 0),(0, -1)}
}
printing_times = {
    '|' : 2 ,
    '-' : 3 ,
    'F' : 5 ,
    '7' : 7 ,
    'L' : 11,
    'J' : 13
}
time_to_print = 0
new_connections = 1
l = len(file) -1
w = len(file[0]) -1

def find_neighbors(y, x):
    if 0 < x < w and file[y][x-1] in ['F', 'L', '-'] and file[y][x+1] in ['7', 'J', '-']:
        return set([(0,-1), (0,1)])
    if 0 < y < l and file[y-1][x] in ['F', '7', '|'] and file[y+1][x] in ['L', 'J', '|']:
        return set([(-1,0),(1,0)])
    if y > 0 and x > 0 and file[y-1][x] in ['F', '7', '|'] and file[y][x-1] in ['F', 'L', '-']:
        return set([(-1,0),(0,-1)])
    if y > 0 and x < w and file[y-1][x] in ['F', '7', '|'] and file[y][x+1] in ['J', '7', '-']:
        return set([(-1,0),(0,1)])
    if y < l and x > 0 and file[y+1][x] in ['L', 'J', '|'] and file[y][x-1] in ['F', 'L', '-']:
        return set([(1,0),(0,-1)])
    if y < l and x < w  and file[y+1][x] in ['L', 'J', '|'] and file[y][x+1] in ['J', '7', '-']:
        return set([(1,0),(0,1)])

    neighbors = set()
    if y > 0 and file[y-1][x] in ['F', '7', '.', '|']:
        neighbors.add((-1,0))
    if y < l  and file[y+1][x] in ['L', 'J', '.', '|']:
        neighbors.add((1,0))
    if x > 0 and file[y][x-1] in ['L', 'F', '.', '-']:
        neighbors.add((0,-1))
    if x < w and file[y][x+1] in ['7', 'J', '.', '-']:
        neighbors.add((0,1))
    return neighbors


def find_connection(n):
    for k, v in connections.items():
        if v == n:
            return k
    return '.'


while new_connections > 0:
    new_connections = 0
    for y in range(l+1):
        for x in range(w+1):
            if file[y][x] == '.':
                n = find_neighbors(y, x)
                if len(n) == 2:
                    new_connections += 1
                    file[y][x] = find_connection(n)

for y in range(l + 1):
    for x in range(w + 1):
        char = file[y][x]
        if char not in {'#', '.'}:
            time_to_print += printing_times[char] * (1 + y + x * 1000) 

print("The number of microseconds would it take to print a partially-repaired mainboard is", time_to_print)
    