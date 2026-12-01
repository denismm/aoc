#!/usr/bin/env python3

import sys
from positions import StrGrid
from itertools import batched

filename = sys.argv[1]

grid: StrGrid = {}

with open(filename, 'r') as f:
    data = [int(s) for s in f.read().split(',')]

for (x, y, id) in batched(data, 3):
    pos = (x, y)
    grid[pos] = str(id)

block_n = len([v for v in grid.values() if v == '2'])
print(block_n)
