#!/usr/bin/env python3
import sys
from positions import read_set_grid, add_direction
filename = sys.argv[1]

with open(filename, 'r') as f:
    w, h, grid = read_set_grid(f)

square_n = 0

for tree in grid:
    # what size squares could there be?
    max_side = max(w - tree[0], h - tree[1])
    for side in range(1, max_side):
        dirs = [(0, side), (side, 0), (side, side)]
        square = True
        for dir in dirs:
            if add_direction(tree, dir) not in grid:
                square = False
                break
        if square:
            square_n += 1

print(square_n)
