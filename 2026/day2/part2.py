from pathlib import Path
from collections import Counter
print("advent of code 2026 day 2")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read()

cnt = Counter(file)
sequence = {v:k  for k,v in (enumerate('roygbv'))}
distance = 0
waypoint = 'r'

for k, v in cnt.items():
    distance += 6 * v - 1

print("The distance the robot travel after rearranging waypoints is ", distance)


    