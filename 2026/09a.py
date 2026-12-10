#!/usr/bin/env python3
import sys
from positions import read_char_grid, print_char_grid, add_direction, Direction, direction_for_symbol, symbol_for_direction, cardinal_directions, scale_direction

filename = sys.argv[1]

with open(filename, 'r') as f:
    w, h, grid = read_char_grid(f, skip_dots=False)

# print(print_char_grid(w, h, grid))

open_for_symbol: dict[str, set[str]] = {
    "-": set("<>"),
    "|": set("v^"),
    "F": set("v>"),
    "7": set("v<"),
    "L": set("^>"),
    "J": set("^<"),
    "#": set()
}

cardinal_set: set[Direction] = set(cardinal_directions)
symbol_for_open: dict[frozenset[Direction], str] = {
    frozenset([direction_for_symbol[c] for c in v]): k for k, v in open_for_symbol.items()
}

reverse_symbol: dict[Direction, str] = { dir: symbol_for_direction[scale_direction(dir, -1)] for dir in cardinal_directions }


damaged = [p for p, v in grid.items() if v == '.']
# print(len(damaged))

while True:
    for p in damaged:
        blocked_dir: set[Direction] = set()
        open_dir: set[Direction] = set()
        for dir, backsymbol in reverse_symbol.items():
            npos = add_direction(p, dir)
            if npos not in grid:
                blocked_dir.add(dir)
                continue
            neighbor = grid[npos]
            if neighbor == '.':
                continue
            if backsymbol in open_for_symbol[neighbor]:
                open_dir.add(dir)
            else:
                blocked_dir.add(dir)
        if len(blocked_dir) == 2:
            open_dir = cardinal_set - set(blocked_dir)
        if len(open_dir) == 2:
            grid[p] = symbol_for_open[frozenset(open_dir)]
    new_damaged = [p for p, v in grid.items() if v == '.']
    if len(damaged) == len(new_damaged):
        break
    damaged = new_damaged
# print(print_char_grid(w, h, grid))

base_for_symbol: dict[str, int] = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

total_print_time = 0
for p, c in grid.items():
    if c not in base_for_symbol:
        continue
    base = base_for_symbol[c]
    factor = 1 + p[1] + p[0] * 1000
    total_print_time += base * factor
print(total_print_time)
