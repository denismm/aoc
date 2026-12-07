#!/usr/bin/env python3
import sys
from positions import Position, add_direction, pos_from_text, pos_to_text
from dataclasses import dataclass
from enum import Enum, auto

filename = sys.argv[1]


# T = InstType
class T(Enum):
    COORDS = auto()
    OFFSET = auto()
    BETWEEN = auto()

@dataclass
class Instruction:
    destination: str
    t: T
    params: list[str]
    coords: Position

instructions: dict[str, Instruction] = {}

locations: dict[str, Position] = {}

with open(filename, 'r') as f:
    for line in f:
        line = line.rstrip()
        inputs = line.split()
        destination = inputs[0]
        inst: Instruction
        if inputs[2] == 'at':
            location = pos_from_text(inputs[3])
            inst = Instruction(destination, T.COORDS, [], location)
        elif inputs[2] == 'between':
            inst = Instruction(destination, T.BETWEEN, [inputs[3], inputs[5]], (0, 0))
        elif inputs[3] == 'from':
            offset = pos_from_text(inputs[2])
            inst = Instruction(destination, T.OFFSET, [inputs[4]], offset)
        else:
            raise ValueError(f"strange instruction {line}")
        instructions[destination] = inst

class MissingInfo(Exception):
    pass

missing: set[str] = {"SHOVEL", "X"}
last_len = len(instructions)
while missing:
    possible_destinations = list(instructions.keys())
    for dest in possible_destinations:
        inst = instructions[dest]
        try:
            if inst.t == T.COORDS:
                locations[dest] = inst.coords
                del instructions[dest]
            elif inst.t == T.OFFSET:
                source = inst.params[0]
                if source not in locations:
                    raise MissingInfo(source)
                locations[dest] = add_direction(locations[source], inst.coords)
                del instructions[dest]
            elif inst.t == T.BETWEEN:
                for source in inst.params:
                    if source not in locations:
                        raise MissingInfo(source)
                (a, b) = inst.params
                new_location = tuple([(c + d) // 2 for c, d in zip(locations[a], locations[b])])
                locations[dest] = new_location
                del instructions[dest]
            if dest in missing:
                print("%", dest, pos_to_text(locations[dest]))
                missing.remove(dest)
        except MissingInfo:
            pass
    if len(instructions) == last_len:
        print(f"% no progress: {last_len} {len(locations)}")
        break
    last_len = len(instructions)

print(f"% no {missing}")
points: list[Position] = list(locations.values())
minx = min([p[0] for p in points])
miny = min([p[1] for p in points])
maxx = max([p[0] for p in points])
maxy = max([p[1] for p in points])
print(minx, miny, maxx, maxy)

print( f"""%!
(dmmlib/base.ps) run
72 softscale 4.25 5.5 translate 4 softscale -1 -1 translate 2 softscale
{maxx - minx} recip {maxy - miny} recip scale
{minx} neg {miny} neg translate
{maxx - minx} 400 div setlinewidth
""")

# workaround for gs bug involving arcs at large distances
print("""
/sdot {
    gsave
        translate
        currentlinewidth dup scale
        4 { 0 1 goto } circrepeat fill
    grestore
} def
""")

for dest, location in locations.items():
    print(f"{location[0]} {location[1]} dot")

print("showpage")
