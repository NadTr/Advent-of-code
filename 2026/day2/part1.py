from pathlib import Path
print("advent of code 2026 day 2")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read()

sequence = {v:k  for k,v in (enumerate('roygbv'))}
distance = 0
waypoint = 'r'

for char in file:
    if char == waypoint:
        distance += 6
    else:
        if sequence[waypoint] < sequence[char]:
            distance += sequence[char] - sequence[waypoint]
        else:
            distance += 6 + (sequence[char] - sequence[waypoint])
        waypoint = char

print("Starting at a red waypoint, the distance the robot travel is ", distance)


    