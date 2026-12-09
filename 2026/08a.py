#!/usr/bin/env python3
import sys

filename = sys.argv[1]

with open(filename, 'r') as f:
    situation: list[str] = [line.rstrip().split(': ')[1] for line in f]
letters: list[str] = list(situation[0])
p_start = int(situation[1])
p_length = int(situation[2])

i = 0
while len(letters) < p_start + p_length:
    addition = letters[i : 2 * i + 1]
    print(f"{i} {addition} {len(letters)}")
    letters += reversed(addition)
    i += 1

print("".join(letters[55:]))
print("".join(letters[p_start - 1 : p_start - 1 + p_length]))
