from pathlib import Path
from collections import defaultdict
print("advent of code 2017 day 8")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()

max_register = 0
registers = defaultdict(int)

for line in file:
    instr, cond = line.split("if")
    instr = instr.split()
    cond = cond.split()
    if eval(str(registers[cond[0]]) + cond[1] + cond[2]):
        registers[instr[0]] += int(instr[2]) * (1 if instr[1] == 'inc' else -1)
        if registers[instr[0]] > max_register:
            max_register = registers[instr[0]]

print("The the largest value in any register during the process is", max_register)