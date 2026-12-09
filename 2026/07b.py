#!/usr/bin/env python3
import sys
from positions import Position, add_direction, pos_from_text, pos_to_text, scale_position, get_direction
from dataclasses import dataclass
from collections import defaultdict
from enum import IntEnum, auto

filename = sys.argv[1]

locations: dict[str, Position] = {}
dimensions: dict[int, set[str]] = {0: set()}

def place(a: str, pos: Position, dimension: int = 0) -> None:
    locations[a] = pos
    dimensions[dimension].add(a)

def cap_point(a: str) -> str:
    if a in locations:
        return a.lower()
    return a

@dataclass(order=True, eq=True, frozen=True)
class InstructionComparison:
    points: tuple[str, ...]
    remainder: str

# T = InstType
class T(IntEnum):
    COORDS = auto()
    OFFSET = auto()
    BETWEEN = auto()
    PROJECT = auto()

@dataclass(order=True, eq=True, frozen=True)
class Instruction:
    destination: str
    t: T
    params: tuple[str, ...]
    coords: Position

    def make_comp(self) -> InstructionComparison:
        return InstructionComparison(
            (self.destination, ) + self.params,
            str(self.t) + str(self.coords),
        )

    def __repr__(self) -> str:
        prefix = f"{cap_point(self.destination)} is"
        if self.t == T.COORDS:
            return(f"{prefix} at {self.coords}")
        elif self.t == T.OFFSET:
            return(f"{prefix} {self.coords} from {cap_point(self.params[0])}")
        elif self.t == T.BETWEEN:
            return(f"{prefix} between {' and '.join([cap_point(a) for a in self.params])}")
        else:
            return ""

instructions: list[Instruction] = []

with open(filename, 'r') as f:
    for line in f:
        line = line.rstrip()
        inputs = line.split()
        destination = inputs[0]
        inst_tuple = tuple(inputs[1:])
        inst: Instruction
        if inputs[2] == 'at':
            location = pos_from_text(inputs[3])
            inst = Instruction(destination, T.COORDS, (), location)
            instructions.append(inst)
        elif inputs[2] == 'between':
            a = inputs[3]
            b = inputs[5]
            inst = Instruction(destination, T.BETWEEN, (a, b), (0, 0))
            instructions.append(inst)
            inst = Instruction(a, T.PROJECT, (b, destination), (0, 0))
            instructions.append(inst)
            inst = Instruction(b, T.PROJECT, (a, destination), (0, 0))
            instructions.append(inst)
        elif inputs[3] == 'from':
            offset = pos_from_text(inputs[2])
            source = inputs[4]
            inst = Instruction(destination, T.OFFSET, (source,), offset)
            instructions.append(inst)
            inst = Instruction(source, T.OFFSET, (destination,), scale_position(offset, -1))
            instructions.append(inst)
        else:
            raise ValueError(f"strange instruction {line}")

print(f"instructions len: {len(instructions)}")

def collapse() -> list[Instruction]:
    canonical: dict[str, str] = {}
    comparisons: list[InstructionComparison] = []
    for inst in instructions:
        new_comp = inst.make_comp()
        for comp in comparisons:
            if comp.remainder != new_comp.remainder:
                continue
            diffs = [ (a, b) for a, b in zip(comp.points, new_comp.points) if a != b]
            if len(diffs) == 1:
                # print(f"found match: {comp} {new_comp}")
                a, b = diffs[0]
                canonical[b] = a
        comparisons.append(new_comp)

    new_instructions: set[Instruction] = set()
    for inst in instructions:
        new_dest = canonical.get(inst.destination, inst.destination)
        new_params = tuple( [canonical.get(a, a) for a in inst.params] )
        new_inst = Instruction(new_dest, inst.t, new_params, inst.coords)
        new_instructions.add(new_inst)
    return sorted(new_instructions)

while True:
    new_instructions = collapse()
    if len(new_instructions) == len(instructions):
        break
    instructions = new_instructions
    print(f"new instructions len: {len(instructions)}")

class MissingInfo(Exception):
    pass

missing: set[str] = {"SHOVEL", "X"}
last_len = len(instructions)
while missing:
    possible_instructions = list(instructions)
    for inst in possible_instructions:
        dest = inst.destination
        if dest in locations:
            instructions.remove(inst)
            continue
        try:
            if inst.t == T.COORDS:
                place(dest, inst.coords)
                instructions.remove(inst)
            elif inst.t == T.OFFSET:
                source = inst.params[0]
                if source not in locations:
                    raise MissingInfo(source)
                place(dest, add_direction(locations[source], inst.coords))
                instructions.remove(inst)
            elif inst.t == T.BETWEEN:
                for source in inst.params:
                    if source not in locations:
                        raise MissingInfo(source)
                (a, b) = inst.params
                new_location = tuple([(c + d) // 2 for c, d in zip(locations[a], locations[b])])
                place(dest, new_location)
                instructions.remove(inst)
            elif inst.t == T.PROJECT:
                for source in inst.params:
                    if source not in locations:
                        raise MissingInfo(source)
                (a, d) = inst.params
                dir = get_direction(locations[a], locations[d])       # A -> D -> B
                new_location = add_direction(locations[d], dir)
                place(dest, new_location)
                instructions.remove(inst)
            if dest in missing:
                print("%", dest, pos_to_text(locations[dest]))
                missing.remove(dest)
        except MissingInfo:
            pass
    if len(instructions) == last_len:
        print(f"% no progress: {len(instructions)=} {len(locations)=}")
        break
    last_len = len(instructions)

if missing:
    print(f"% no {missing}")

exit(0)
for inst in instructions:
    if (str(inst)):
        print(inst)

exit(0)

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
