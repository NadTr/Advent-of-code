from pathlib import Path
from collections import defaultdict
print("advent of code 2017 day 8")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()

registers = defaultdict(int)

for line in file:
    instr, cond = line.split("if")
    instr = instr.split()
    cond = cond.split()
    if eval(str(registers[cond[0]]) + cond[1] + cond[2]):
        registers[instr[0]] += int(instr[2]) * (1 if instr[1] == 'inc' else -1)

print("The the largest value in any register at the end of the process is", max(registers.values()))