#!/usr/bin/env python3

import os
import sys
from positions import StrGrid, Position, print_char_grid
from intcode import Program, read_program, IntCodeComputer
from typing import Iterator

start_memory: Program = read_program(sys.argv[1])
# clink clink
start_memory[0] = 2

sprites: str = " #X_o"
grid: StrGrid = {}
SCORE_POS: Position = (-1, 0)
score = 0
max_x: int = 0
max_y: int = 0
ticks: int = 0

def print_grid() -> None:
    os.system('clear')
    print(score)
    print()
    print(print_char_grid(max_x + x, max_y + y, grid, default=" "))

class FakePlayer( Iterator[int] ):
    def __next__(self) -> int:
        global ticks
        ticks += 1
        # print_grid()
        # x coords of ball and paddle
        ball_x = [p for p, c in grid.items() if c == 'o'][0][0]
        paddle_x = [p for p, c in grid.items() if c == '_'][0][0]
        if ball_x < paddle_x:
            return -1
        elif ball_x > paddle_x:
            return 1
        else:
            return 0

fake_player = FakePlayer()

queue: list[int] = []
brain = IntCodeComputer( start_memory, fake_player)
feed = iter(brain.run())

while True:
    try:
        x = next(feed)
        y = next(feed)
        id = next(feed)
    except StopIteration:
        break
    except RuntimeError:
        print_grid()

    pos: Position = (x, y)
    if pos == SCORE_POS:
        if id != score and False:
            ball_pos = [p for p, c in grid.items() if c == 'o'][0]
            print(ticks, ball_pos, id - score)
        score = id
        continue
    max_x = max(x, max_x)
    max_y = max(y, max_y)
    grid[pos] = sprites[id]

print_grid()
