from pathlib import Path
import re
print("advent of code 2026 day 8")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    seed, start, length = f.read().splitlines()

discard, seed = seed.split(': ')
seed = seed.strip()
start = int(re.findall(r'\d+', start)[0]) - 1
length = int(re.findall(r'\d+', length)[0])

password = seed
step = 1

while(len(password) < start + length):
    addon = password[step - 1 : 2 * step - 1]
    password += addon[::-1]
    step += 1

print("The password is", password[start:start + length])
    