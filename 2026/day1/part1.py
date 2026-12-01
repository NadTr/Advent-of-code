from pathlib import Path
from collections import Counter
print("advent of code 2026 day 1")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = list(map(int, f.read().splitlines()))

result = 1
cnt = Counter(file)

sorted_cnt = {key: value for key, 
               value in sorted(cnt.items(), 
                               key=lambda item: item[1], reverse= True)}

keys = list(sorted_cnt.keys())

for i in keys[:3]:
    result *= i

print("The result of the multiplication of the three most frequent ID is ", result)


    