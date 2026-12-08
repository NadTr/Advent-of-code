from pathlib import Path
print("advent of code 2026 day 3")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()

square_cnt = 0
trees = []

for x, line in enumerate(file):
    if '#' in line:
        for y, v in list((enumerate(line))):
            if v == '#':
                trees.append((x, y))

for (x, y) in trees:
    for i in range(0, len(file) - x):
        for j in range(1, len(file) - y):
            if (x + i, y + j) in trees and (x + j, y - i) in trees and (x + j + i, y + j - i) in trees:
                square_cnt += 1

print("The squares that the map contain is", square_cnt)


    