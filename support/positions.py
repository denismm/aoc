from io import TextIOBase
from typing import Optional, Iterable
from math import sqrt

Position = tuple[int, ...]
Direction = Position

SetGrid = set[Position]
StrGrid = dict[Position, str]
IntGrid = dict[Position, int]
FrozenSetGrid = frozenset[Position]
AnySetGrid = Iterable[Position]

ORIGIN: Position = (0, 0)

def pos_from_text(desc: str) -> Position:
    coords = [ int(s.strip()) for s in desc.split(',')]
    return tuple(coords)

def pos_to_text(pos: Position) -> str:
    return ",".join([str(c) for c in pos])

# grid operations

def read_set_grid(f: TextIOBase, symbol: str = '#') -> tuple[int, int, SetGrid]:
    width = 0
    height = 0
    grid: SetGrid = set()
    for y, line in enumerate(f):
        line = line.rstrip()
        if line == "":
            break
        if not width:
            width = len(line)
        for x, char in enumerate(line):
            if char == symbol:
                grid.add((x, y))
    if len(grid) == 0:
        raise ValueError("empty grid")
    height = y + 1
    return width, height, grid


def read_char_grid(
    f: TextIOBase,
    skip_dots: bool = True,
    transformation: Optional[dict[str, str]] = None,
) -> tuple[int, int, StrGrid]:
    width = 0
    height = 0
    grid: StrGrid = {}
    for y, line in enumerate(f):
        line = line.rstrip()
        if line == "":
            break
        if transformation is not None:
            line = ''.join([transformation.get(c, c) for c in line])
        if not width:
            width = len(line)
        for x, char in enumerate(line):
            if skip_dots and char == ".":
                continue
            grid[(x, y)] = char
    if len(grid) == 0:
        raise ValueError("empty grid")
    height = y + 1
    return width, height, grid


def print_set_grid(width: int, height: int, grid: AnySetGrid) -> str:
    output: str = ""
    for y in range(height):
        for x in range(width):
            s: str = '.'
            if (x, y) in grid:
                s = '#'
            output += s
        output += "\n"
    return output


def print_char_grid(width: int, height: int, grid: StrGrid, default: str =".") -> str:
    output: str = ""
    for y in range(height):
        for x in range(width):
            position = (x, y)
            s: str = default
            if position in grid:
                s = grid[position]
            output += s
        output += "\n"
    return output

def translate_set_grid(grid: AnySetGrid, direction: Direction) -> SetGrid:
    return { add_direction(p, direction) for p in grid }

# realign grid to have nw corner at 0,0
def corner_set_grid(grid: AnySetGrid) -> SetGrid:
    dx = -1 * min([p[0] for p in grid])
    dy = -1 * min([p[1] for p in grid])
    direction = (dx, dy)
    return translate_set_grid( grid, direction)

# flip horizontally about x = 0
def flip_set_grid(grid: AnySetGrid) -> SetGrid:
    return { (-x, y) for (x, y) in grid }

# rotate 180 degrees around 0,0
def spin_set_grid(grid: AnySetGrid) -> SetGrid:
    return { (-x, -y) for (x, y) in grid }

# rotate 90 degrees clockwise around 0,0
def rotate_set_grid(grid: AnySetGrid) -> SetGrid:
    return { (-y, x) for (x, y) in grid }

# direction operations

FloatDirection = tuple[float, ...]

cardinal_directions: tuple[Direction, ...] = ((1, 0), (0, 1), (-1, 0), (0, -1))
direction_symbols = ">v<^"
udlr_symbols = "RDLU"
news_symbols = "ESWN"
direction_for_symbol = {k: v for k, v in zip(direction_symbols, cardinal_directions)}
symbol_for_direction = {k: v for k, v in zip(cardinal_directions, direction_symbols)}
direction_for_udlr = {k: v for k, v in zip(udlr_symbols, cardinal_directions)}
direction_for_news = {k: v for k, v in zip(news_symbols, cardinal_directions)}
zeta_directions: tuple[Direction, ...] = tuple(
    (x, y) for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y
)


def add_direction(position: Position, dir: Direction) -> Position:
    return tuple([p + d for p, d in zip(position, dir)])


def scale_position(pos: Position, scale: int) -> Position:
    return tuple(p * scale for p in pos)


def scale_direction(dir: Direction, scale: int) -> Direction:
    return tuple(d * scale for d in dir)


def div_position(pos: Position, divisor: int) -> Position:
    return tuple(p // divisor for p in pos)


def div_direction(dir: Direction, divisor: int) -> Position:
    return tuple(d // divisor for d in dir)


def get_direction(source: Position, target: Position) -> Direction:
    return tuple([t - s for s, t in zip(source, target)])


def manhattan(source: Position, target: Position) -> int:
    return sum([abs(s - t) for s, t in zip(source, target)])

def euclidean(source: Position, target: Position) -> float:
    return sqrt(sum([(s - t) ** 2 for s, t in zip(source, target)]))
