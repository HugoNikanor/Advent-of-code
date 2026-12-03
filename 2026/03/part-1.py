#!/usr/bin/env python3

from typing import TypeVar
import sys

T = TypeVar('T')

def index_all(row: list[T], target: T, start: int) -> list[int]:
    """Return the list of indices containing the target element, searching from `start` and forward."""
    entries: list[int] = []
    try:
        while True:
                entry = row.index(target, start + 1)
                entries.append(entry)
                start = entry
    except ValueError:
        return entries



def detect_squares(x: int, y: int, world: list[str]) -> int:
    count = 0
    # This string->list conversion probably slow. Should be "treat
    # this list as an indexable thingy"
    for next_tree in index_all(list(world[y]), '#', x):
        distance = next_tree - x
        try:
            if world[y + distance][x + distance] == '#' and world[y + distance][x] == '#':
                count += 1
        except IndexError:
            continue
    return count

world = [l.strip() for l in open(sys.argv[1]).readlines()]
square_count = 0

for (y, row) in enumerate(world):
    for (x, cell) in enumerate(row):
        if cell == '#':
            square_count += detect_squares(x, y, world)

print(square_count)
