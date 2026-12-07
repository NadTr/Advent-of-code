from pathlib import Path
print("advent of code 2026 day 7")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    file = f.read().splitlines()

locations = {}

for line in file:
    key, val = line.split(' is ')
    locations.update({key: val})

def find_location(item):
    global locations
    if 'at' in locations[item]:
        x,y = locations[item][2:].split(',')
        locations[item] = (int(x), int(y))
    elif 'between' in locations[item]:
        item1, item2 = locations[item][len('between'):].split(' and ')
        x1, y1 = find_location(item1.strip())
        x2, y2 = find_location(item2.strip())
        locations[item] = ((x1 + x2)//2, (y1 + y2)//2)
    elif 'from' in locations[item]:
        loc, item1 = locations[item].split(' from ')
        x1, y1 = find_location(item1.strip())
        x2, y2 = loc.split(',')
        locations[item] = (x1 + int(x2), y1 + int(y2))
    return locations[item]

print("The coordinates of the SHOVEL are", find_location('SHOVEL'))
    