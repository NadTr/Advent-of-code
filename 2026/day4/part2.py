from pathlib import Path
print("advent of code 2026 day 4")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()

instr_cnt = 0

def add_letters_to_line(line):
    for l in range(1, len(line)):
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
        

instr_cnt += add_letters_to_line(''.join(file))

print("The fewest number of instructions required to reprint the single giant barcode is", instr_cnt)
    