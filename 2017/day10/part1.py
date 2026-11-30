from pathlib import Path
print("advent of code 2017 day 10")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = list(map(int, f.read().split(',')))

list_size = 256
index = 0
skip_size = 0
knot = list(range(0, list_size))

for i in file:
    if index + i < list_size:
        knot = knot[:index] + knot[index:index+i][::-1] + knot[index+i:]
    else:
        report = (index + i) % list_size
        wrap = knot[index:] + knot[:report]
        wrap = wrap[::-1]
        knot = wrap[-report:] + knot[report:index] + wrap[:-report]

    index = (index + i + skip_size) % list_size
    skip_size += 1

print("The result of multiplying the first two numbers in the list is", knot[0]*knot[1])