#!/usr/bin/env python3

import sys
from intcode import IntCodeComputer, read_program, Program
from positions import IntGrid, Position, direction_for_symbol, direction_symbols, add_direction
from dataclasses import dataclass

filename = sys.argv[1]
start_memory: Program = read_program(filename)


@dataclass
class Turtle:
    pos: Position
    dir: str

    def turn(self, right: int):
        diridx = direction_symbols.index(self.dir)
        if right == 0:
            diridx -= 1
        else:
            diridx += 1
        self.dir = direction_symbols[diridx % 4]


turtle = Turtle( (0, 0), '^' )

hull: IntGrid = {}

queue: list[int] = [0]

brain = IntCodeComputer( start_memory, queue)

feed = iter(brain.run())

while True:
    try:
        paint = next(feed)
        right = next(feed)
    except StopIteration:
        break
    hull[turtle.pos] = paint
    turtle.turn(right)
    turtle.pos = add_direction(turtle.pos, direction_for_symbol[turtle.dir])
    current_color = hull.get(turtle.pos, 0)
    queue.append(current_color)

print(len(hull))
