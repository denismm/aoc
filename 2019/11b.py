#!/usr/bin/env python3

import sys
from intcode import IntCodeComputer, read_program, Program
from positions import IntGrid, Position, direction_for_symbol, direction_symbols, add_direction, SetGrid, corner_set_grid, print_set_grid
from dataclasses import dataclass

filename = sys.argv[1]
start_memory: Program = read_program(filename)


@dataclass
class Turtle:
    pos: Position
    dir: str

    def turn(self, right: int) -> None:
        diridx = direction_symbols.index(self.dir)
        if right == 0:
            diridx -= 1
        else:
            diridx += 1
        self.dir = direction_symbols[diridx % 4]


turtle = Turtle( (0, 0), '^' )

hull: IntGrid = {(0, 0): 1}

queue: list[int] = [hull[turtle.pos]]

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

registration: SetGrid = set([k for k, v in hull.items() if v == 1])
registration = corner_set_grid(registration)
max_x = max([p[0] for p in registration])
max_y = max([p[1] for p in registration])

print(print_set_grid(max_x + 1, max_y + 1, registration))
