#!/usr/bin/env python3
import sys
from positions import read_set_grid, add_direction, get_direction, Direction
filename = sys.argv[1]

with open(filename, 'r') as f:
    w, h, grid = read_set_grid(f)

square_n = 0

# looking at every pair give 2x the answer and I'm not satisfied with that
# so look at only angles from 0 to not-quite-90
# this turns out to be faster anyway :)
for A in grid:
    for B in grid:
        ab_dir: Direction = get_direction(A, B)
        if ab_dir[0] < 0 or ab_dir[1] <= 0:
            continue
        ac_dir: Direction = (ab_dir[1], -1 * ab_dir[0])
        C = add_direction(A, ac_dir)
        if C not in grid:
            continue
        D = add_direction(B, ac_dir)
        if D not in grid:
            continue
        square_n += 1

print(square_n)
