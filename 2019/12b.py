#!/usr/bin/env python3

import sys
from positions import Position, Direction, add_direction, scale_direction, manhattan
from dataclasses import dataclass
from itertools import combinations
from math import lcm

filename = sys.argv[1]

ORIGIN: Position = (0, 0, 0)

MoonSlice = tuple[int, int]

@dataclass(repr=True)
class Moon:
    p: Position
    d: Direction

    @property
    def energy(self) -> int:
        return manhattan(ORIGIN, self.p) * manhattan(ORIGIN, self.d)

    def slice(self, c: int) -> MoonSlice:
        return (self.p[c], self.d[c])

ComponentState = tuple[MoonSlice, ...]

moons: list[Moon] = []


with open(filename, 'r') as f:
    for line in f:
        line = line.rstrip()
        line = line.strip('<>')
        components: list[int] = []
        for component in line.split(','):
            components.append(int(component.strip('xyz= ')))
        p: Position = tuple(components)
        moons.append(Moon(p, (0, 0, 0)))

def get_state(c: int) -> ComponentState:
    return tuple([moon.slice(c) for moon in moons])

seen_time: dict[int, dict[ComponentState, int]] = {}
for c in range(3):
    seen_time[c] = {get_state(c): 0}

loops: dict[int, int] = {}

moon_n = len(moons)
i = 0
while True:
    i += 1
    # accelerate
    for combo in combinations(moons, 2):
        a, b = combo
        acceleration: list[int] = [0, 0, 0]
        for c in range(3):      # component indices
            ac = a.p[c]
            bc = b.p[c]
            if ac == bc:
                continue
            adjustment = 1 if ac < bc else -1
            acceleration[c] = adjustment
        accel: Direction = tuple(acceleration)
        a.d = add_direction(a.d, accel)
        b.d = add_direction(b.d, scale_direction(accel, -1))
    # move
    for moon in moons:
        moon.p = add_direction(moon.p, moon.d)

    for c in range(3):
        if c not in loops:
            comp_state = get_state(c)
            if comp_state in seen_time[c]:
                return_time = seen_time[c][comp_state]
                if return_time != 0:
                    raise ValueError(f"time arrow for component {c}, {return_time=} {i=}") 
                loops[c] = i - return_time
                if len(loops) == 3:
                    print(loops)
                    print(lcm(*loops.values()))
                    exit(0)
            else:
                seen_time[c][comp_state] = i
