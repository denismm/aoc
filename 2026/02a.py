#!/usr/bin/env python3
import sys
from collections import Counter
filename = sys.argv[1]

with open(filename, 'r') as f:
    program = f.read().rstrip()

waypoints = "roygbv"
cycle = len(waypoints)

def run_program(program: str) -> int:
    position = 0

    for color in program:
        new_mod = waypoints.index(color)
        step = (new_mod - position % cycle) % cycle
        if step == 0:
            step = cycle
        position += step
    return position

print(run_program(program))

# clearly you want to take all the Rs, then Vs, etc

rev_sort = "rvbgyo"
color_counter: Counter[str] = Counter()
for color in program:
    color_counter[color] += 1

new_program: str = ""
for color in rev_sort:
    new_program += color * color_counter[color]

# print(new_program)
print(run_program(new_program))
