from pathlib import Path
print("advent of code 2026 day 3")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()

square_cnt = 0
trees = {}

for i, line in enumerate(file):
    if '#' in line:
        sequence = {'#' : [], '.': []}
        for k,v in (enumerate(line)):
            sequence[v].append(k)
        trees.update({i: sequence['#']})

for x, y_list in trees.items():
    for y in y_list:
        for i in y_list:
            l = i - y
            if l > 0 and x + l in trees.keys() and y in trees[x + l] and i in trees[x + l]:
                square_cnt += 1

print("The squares that the map contain is", square_cnt)


    