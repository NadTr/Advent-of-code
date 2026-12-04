from pathlib import Path
print("advent of code 2026 day 4")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()

instr_cnt = 0

def find_smallest_pattern(line):
    pattern = ''
    for char in line:
        pattern += char
        patterned_line = pattern * (1 + len(line)//len(pattern))
        if line == patterned_line[:len(line)]:
            return len(pattern)


def add_letters_to_line(line, letters):
    for l in range(len(letters), len(line)):
        pattern = list(line[:l])
        for j, c in enumerate(line[l:]):
            i = j % l
            if c != '?':
                if pattern[i] == '?':
                    pattern[i] = c
                elif pattern[i] != c:
                    break
            if j == len(line) - l - 1 :
                return l
    return len(line)
        

for line in file:
    if '?' in line:
        letters = set(list(line))
        letters.remove('?')
        if len(letters) <= 1:
            instr_cnt += 1
        else:
            instr_cnt += add_letters_to_line(line, letters)
    else:
        instr_cnt += find_smallest_pattern(line)

print("The total number of required instructions is", instr_cnt)
    