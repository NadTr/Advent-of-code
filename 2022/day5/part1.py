from pathlib import Path
from itertools import batched
print("advent of code 2022 day 5")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    cargo, moves = f.read().split("\n\n")
    cargo = cargo.splitlines()
    moves = moves.splitlines()
    cargo = cargo[::-1]

stacks = {}
top = ''

for i in list(map(int, cargo[0].split())):
    stacks.update({i:[]})

for line in cargo[1:]:
    for i, box in enumerate(batched(line, 4)):
        if box[1] != ' ':
            stacks[i+1].append(box[1])

for line in moves:
    line = line.split()
    number, stack_from, stack_to = int(line[1]), int(line[3]), int(line[5])
    for i in range(number):
        if stack_from:
            box = stacks[stack_from].pop()
            stacks[stack_to].append(box)

for s in stacks:
    top += stacks[s].pop()

print("The crates that end up on top of each stack is", top )