#!/usr/bin/env python3

import sys
from positions import Position, Direction, add_direction, scale_direction, manhattan
from dataclasses import dataclass
from itertools import combinations

filename = sys.argv[1]
iterations = int(sys.argv[2])

ORIGIN: Position = (0, 0, 0)

@dataclass(repr=True)
class Moon:
    p: Position
    d: Direction

    @property
    def energy(self) -> int:
        return manhattan(ORIGIN, self.p) * manhattan(ORIGIN, self.d)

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

moon_n = len(moons)
for i in range(iterations):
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

for moon in moons:
    print(moon)

print(sum([moon.energy for moon in moons]))
