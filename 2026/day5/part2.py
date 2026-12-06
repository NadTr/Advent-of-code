from pathlib import Path
import re
print("advent of code 2026 day 5")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    buttons = f.read().split()

press = 3
total = 0
all_numbers = set()
numbers_to_evaluate = {0}

def push_one_button(button, res):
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

while len(numbers_to_evaluate - all_numbers) != 0:
    all_numbers |= numbers_to_evaluate 
    new_numbers = set()
    for n in numbers_to_evaluate:
        for button in buttons:
            res = push_one_button(button, n)
            if len(str(res)) <= 4:
                new_numbers.add(res)
    numbers_to_evaluate = new_numbers

print("The sum of every number reachable in any number of button presses is", sum(all_numbers)) 