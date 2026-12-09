#!/usr/bin/env python3
import sys
from math import sqrt, floor

filename = sys.argv[1]

with open(filename, 'r') as f:
    situation: list[str] = [line.rstrip().split(': ')[1] for line in f]
seed = situation[0]
p_start = int(situation[1]) - 1
p_length = int(situation[2])

print(situation)

letters: list[str] = list(seed)
seed_n = len(seed)

# find cycle of start point
def cycle_for_point(e: int) -> float:
    return (-1 + sqrt(1 + 8 * (e - seed_n))) / 2

start_cycle: float = cycle_for_point(p_start)
end_cycle: float = cycle_for_point(p_start + p_length)
print(f"{start_cycle=} {end_cycle=}")
pass_cycle = floor(start_cycle)
pass_end_cycle = floor(end_cycle)

cycle_start: int = seed_n + (pass_cycle * (pass_cycle + 1)) // 2
cycle_end: int = seed_n + (pass_end_cycle * (pass_end_cycle + 1)) // 2
offset = p_start - cycle_start
print(f"{cycle_start=} {offset=} {cycle_end=}")

i = 0
def addition(i: int) -> list[str]:
    return list(reversed(letters[i: 2 * i + 1]))

while len(letters) < 2 * end_cycle + 1:
    a = addition(i)
    print(f"{i} {a} {len(letters)}")
    letters += a
    i += 1

print("".join(letters))

distant_letters: list[str] = []
for i in range(pass_cycle, pass_end_cycle + 1):
    distant_letters += addition(pass_cycle)
print(f"{cycle_start} {distant_letters}")
password = distant_letters[offset : offset + p_length]
print("".join(password))

exit(0)

p_start += 100000000000000

