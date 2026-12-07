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

while instructions:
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
            if dest == 'SHOVEL':
                print(pos_to_text(locations[dest]))
                exit(0)
        except MissingInfo:
            pass

print("no shovel")
