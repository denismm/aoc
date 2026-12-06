#!/usr/bin/env python3
import sys
filename = sys.argv[1]

def apply_button(button: str, start: str) -> str:
    end: str
    if len(button) == 1:
        end = start + button
    elif button[0] == '*':
        end = str(int(start) * int(button[1:]))
    elif button[0] == '/':
        end = str(int(start) // int(button[1:]))
    elif button[1:3] == '->':
        end = start.replace(button[0], button[3])
    elif button == "oct":
        end = f"{int(start):o}"
    elif button == "bksp":
        end = start[:-1]
    return end.lstrip('0')


with open(filename, 'r') as f:
    data = f.read().rstrip()
    buttons = [s[1:-1] for s in data.split()]

print(buttons)

seen: set[str] = {"0"}
frontier: set[str] = set(seen)

i = 0
def report() -> None:
    print(f"{i} buttons: {len(seen)=}")
    print(sum([int(s) for s in seen]))

while frontier:
    i += 1
    old_frontier = frontier
    frontier = set()
    for entry in old_frontier:
        for button in buttons:
            new_entry = apply_button(button, entry)
            if new_entry == "":
                continue
            if len(new_entry) > 4:
                continue
            if new_entry in seen:
                continue
            frontier.add(new_entry)
            seen.add(new_entry)
    if i == 3:
        report()
report()
