#!/usr/bin/env python3
import sys
from collections import defaultdict
from positions import StrGrid, Position, Direction, add_direction, get_direction
from typing import Optional

filename = sys.argv[1]

connections: dict[str, set[str]] = defaultdict(set)
with open(filename, 'r') as f:
    for line in f:
        line = line.rstrip()
        source, targets = line.split('-')
        for target in targets.split(','):
            connections[source].add(target)
            connections[target].add(source)

cardinality_for_light: dict[str, int] = { source: len(targets) for source, targets in connections.items() }
lights_by_cardinality: dict[int, set[str]] = {2: set(), 3: set(), 4: set()}
for l, c in cardinality_for_light.items():
    lights_by_cardinality[c].add(l)

# like a puzzle
grid: StrGrid = {}
location: dict[str, Position] = {}
def add_to_grid(light: str, pos: Position) -> None:
    grid[pos] = light
    location[light] = pos

first: str = lights_by_cardinality[2].pop()
add_to_grid(first, (0, 0))

next_edges = connections[first]
top = next_edges.pop()
assert cardinality_for_light[top] == 3
add_to_grid(top, (1, 0))

left = next_edges.pop()
assert cardinality_for_light[left] == 3
add_to_grid(left, (0, 1))
last_bl: Position = (0, 1)

reached_bottom = False
bottom_extent = 0
reached_right = False
right_extent = 0

grid_complete = False
while not grid_complete:
    pos: Position = add_direction(last_bl, (0, 1))
    last_candidates: set[str] = set()
    west: Optional[Position] = None
    north: Position = last_bl
    while True:
        next_lights: set[str]
        candidates: set[str]
        if north[1] < 0:
            candidates = set(last_candidates)
        else:
            candidates = set([c for c in connections[grid[north]] if c not in location])
        if len(last_candidates) == 0:
            next_lights = candidates & (lights_by_cardinality[2] | lights_by_cardinality[3])
            last_bl = pos
            if reached_bottom:
                last_bl = add_direction(pos, (1, -1))
        else:
            next_lights = last_candidates & candidates
        assert len(next_lights) == 1
        if not (reached_bottom and west is None):       # skip below bottom
            next_light = next_lights.pop()
            if cardinality_for_light[next_light] == 2:
                if pos[0] == 0:
                    reached_bottom = True
                    bottom_extent = pos[1]
                elif pos[1] == 0:
                    reached_right = True
                    right_extent = pos[0]
                else:
                    grid_complete = True
            add_to_grid(next_light, pos)
            candidates.remove(next_light)
        pos = add_direction(pos, (1, -1))
        last_candidates = candidates
        west = north
        north = add_direction(pos, (0, -1))
        if pos[1] < 0 or (reached_right and pos[0] > right_extent):
            break

center = (right_extent // 2, bottom_extent // 2)
print(grid[center])

target_coords: dict[str, Position] = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}
target_12 = get_direction(target_coords["1"], target_coords["2"])
actual_12 = get_direction(location["1"], location["2"])
if abs(actual_12[0]) == abs(target_12[1]):
    location = {light: (pos[1], pos[0]) for light, pos in location.items()}
    actual_12 = get_direction(location["1"], location["2"])
flips = [ tc // ac for tc, ac in zip(target_12, actual_12)]
location = {light: tuple([comp * flip for comp, flip in zip(pos, flips)]) for light, pos in location.items()}
actual_12 = get_direction(location["1"], location["2"])

assert target_12 == actual_12
offset: Direction = get_direction(location["1"], target_coords["1"])
print(",".join([str(x) for x in add_direction(location["2026"], offset)]))
