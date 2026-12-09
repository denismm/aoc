#!/usr/bin/env python3
import sys
from math import sqrt, floor, ceil

filename = sys.argv[1]

with open(filename, 'r') as f:
    situation: list[str] = [line.rstrip().split(': ')[1] for line in f]
seed = situation[0]
p_start = int(situation[1]) - 1
p_length = int(situation[2])

p_start += 100000000000000

print(situation)

letters: list[str] = list(seed)
seed_n = len(seed)

# find cycle of start point
def cycle_for_point(e: int) -> float:
    return (-1 + sqrt(1 + 8 * (e - seed_n))) / 2

def point_for_cycle(i: int) -> int:
    return seed_n + (i * (i + 1)) // 2

i = 0
def addition(i: int) -> list[str]:
    return list(reversed(letters[i: 2 * i + 1]))

start_cycle: float = cycle_for_point(p_start)
end_cycle: float = cycle_for_point(p_start + p_length)
print(f"{start_cycle=} {end_cycle=}")
pass_cycle = floor(start_cycle)
pass_end_cycle = ceil(end_cycle)

cycle_start: int = point_for_cycle(pass_cycle)
cycle_end: int = point_for_cycle(pass_end_cycle)
offset = p_start - cycle_start
print(f"{cycle_start=} {offset=} {cycle_end=}")

while len(letters) <= 2 * pass_end_cycle + 1:
    a = addition(i)
    # print(f"{i} {a} {len(letters)}")
    letters += a
    i += 1

# print("".join(letters))

distant_letters: list[str] = []
for i in range(pass_cycle, pass_end_cycle):
    distant_letters += addition(i)
# print(f"{cycle_start} {distant_letters}")
password = distant_letters[offset : offset + p_length]
print("".join(password))

