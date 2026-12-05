from pathlib import Path
from itertools import product
import re
print("advent of code 2026 day 5")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    buttons = f.read().split()

press = 3
total = 0
numbers = set()
operations = []
for i in range(1, press + 1):
    operations += product(buttons, repeat=i)     

def use_button(button, res):
    if button == '[oct]':
        return int(oct(res)[2:])
    elif button == '[bksp]':
        return int(str(res)[:-1] or 0)
    elif '*' in button:
        return res * int(button[2])
    elif '/' in button:
        return res // int(button[2])
    elif '->' in button:
        s = str(res)
        res = re.sub(button[1], button[4], s)
        return int(res)
    else:
        return int(str(res) + button[1])

for n in operations:
    res = 0
    for i in range(0, len(n)):
        res = use_button(n[i], res)
    numbers.add(res)

print("The sum of every number reachable in at most three button presses is", sum(numbers))
    