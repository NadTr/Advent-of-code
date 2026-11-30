from pathlib import Path
print("advent of code 2022 day 6")

script_location = Path(__file__).absolute().parent
with open(script_location /'input.txt') as f:
    signal = f.read()

def find_message(s):
    for i in range(14, len(s)):
        packet = signal[i-14:i]
        if len(set(packet)) == len(packet):
            return i


print("The number of characters processed before the first start-of-packet marker is detected is", find_message(signal) )