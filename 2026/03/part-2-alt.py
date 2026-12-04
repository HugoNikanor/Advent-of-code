#!/usr/bin/env python3

from typing import TypeVar
import sys
import random
from math import tau, cos, sin

T = TypeVar('T')

world = [l.strip() for l in open(sys.argv[1]).readlines()]

tree_list = [(x, y) 
             for x in range(len(world[0]))
             for y in range(len(world))
             if world[y][x] == '#']

count = 0
for (x, y) in tree_list:
    next_trees = [(nx, ny) for (nx, ny) in tree_list if nx > x and ny >= y]
    for (nx, ny) in next_trees:
        dx = nx - x
        dy = ny - y

        my = ny + dx
        mx = nx - dy
        oy = my - dy
        ox = mx - dx

        if my < 0 or mx < 0 or oy < 0 or ox < 0:
            continue

        try:
            if world[my][mx] == '#' and \
               world[oy][ox] == '#':
                count += 1
        except IndexError:
            continue

print(count)
