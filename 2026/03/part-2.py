#!/usr/bin/env python3

# Similar to part 1, BUT
# Instead of only seacrhing for trees at 0 rads
# We must search for trees in the directions [0, tau/4) rads
# E.g. from [x + 1, width), [y, height)
# (x + 1 removes "straight down" case, since that's handled by the
# "right case" of another tree)
#

graphics = False

from typing import TypeVar
import sys
if graphics:
    from SimpleGraphics import *
import random
from math import tau, cos, sin

T = TypeVar('T')

scale = 4
radius = 0.4

def detect_squares_diag(x: int, y: int, world: list[str]) -> int:
    count = 0
    for (ny, row) in list(enumerate(world))[y::]:
        for (nx, cell) in list(enumerate(row))[x+1::]:
            if cell == '#':
                # We now have a line from (x, y) to (nx, ny)
                dx = nx - x
                dy = ny - y

                my = ny + dx
                mx = nx - dy
                oy = my - dy
                ox = mx - dx

                if my < 0 or mx < 0 or oy < 0 or ox < 0:
                    continue
                try:
                    # (nx - dy, ny + dx)
                    # (mx - dx, my - dy)
                    if world[my][mx] == '#' and \
                       world[oy][ox] == '#':
                        # print((x, y), (nx, ny), (mx, my), (ox, oy))
                        count += 1

                        if graphics:
                            setColor(random.randint(0, 255),
                                     random.randint(0, 255),
                                     random.randint(0, 255))
                            direction = random.random() * tau
                            offset_x = cos(direction) * (radius - 0.1)
                            offset_y = sin(direction) * (radius - 0.1)
                            offset = random.randint(int(-(scale/4)), int(scale/4))
                            line(( x + 1 + offset_x) * scale, ( y + 1 + offset_y) * scale,
                                 (nx + 1 + offset_x) * scale, (ny + 1 + offset_y) * scale)
                            line((nx + 1 + offset_x) * scale, (ny + 1 + offset_y) * scale,
                                 (mx + 1 + offset_x) * scale, (my + 1 + offset_y) * scale)
                            line((mx + 1 + offset_x) * scale, (my + 1 + offset_y) * scale,
                                 (ox + 1 + offset_x) * scale, (oy + 1 + offset_y) * scale)
                            line((ox + 1 + offset_x) * scale, (oy + 1 + offset_y) * scale,
                                 ( x + 1 + offset_x) * scale, ( y + 1 + offset_y) * scale)

                except IndexError:
                    continue
    return count


world = [l.strip() for l in open(sys.argv[1]).readlines()]
square_count = 0

for (y, row) in enumerate(world):
    for (x, cell) in enumerate(row):
        if cell == '#':
            if graphics:
                setFill(None)
                setOutline("black")
                circle((x + 1) * scale, (y + 1) * scale, radius * 2 * scale)
            square_count += detect_squares_diag(x, y, world)

print(square_count)
