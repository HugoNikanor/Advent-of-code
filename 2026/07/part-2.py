#!/usr/bin/env python3

import re
from typing import Literal
from v2 import V2
import z3


Instruction = tuple[Literal['at'], str, V2] \
        | tuple[Literal['from'], str, V2, str] \
        | tuple[Literal['between'], str, str, str]

instructions: list[Instruction] = []

with open('input') as f:
    for line in f:
        if m := re.match(r'(\w+) is at ([+-]?\d+),([+-]?\d+)', line):
            instructions.append(('at', m[1], V2(int(m[2]), int(m[3]))))
        elif m := re.match(r'(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)', line):
            instructions.append(('from', m[1], V2(int(m[2]), int(m[3])), m[4]))
        elif m := re.match(r'(\w+) is between (\w+) and (\w+)', line):
            instructions.append(('between', m[1], m[2], m[3]))

def get_symbol(name: str):
    return z3.Reals(f'{name}-x {name}-y')

s = z3.Solver()


for instruction in instructions:
    match instruction:
        case ('at', name, v):
            x, y = get_symbol(name)
            s.add(x == v.x, y == v.y)
        case ('from', name, dv, other):
            ax, ay = get_symbol(name)
            bx, by = get_symbol(other)
            s.add(ay == by + dv.y, ax == bx + dv.x)
        case ('between', name, a, b):
            nx, ny = get_symbol(name)
            ax, ay = get_symbol(a)
            bx, by = get_symbol(b)
            s.add(nx == (ax + bx) / 2, ny == (ay + by) / 2)


# Part 2
print(s.check())
# for c in s.assertions():
#     print(c)

# for k, v in s.statistics():
#     print(k, ' : ', v)

m = s.model()

print(f'{m[z3.Real('SHOVEL-x')]},{m[z3.Real('SHOVEL-y')]}')
print(f'{m[z3.Real('X-x')]},{m[z3.Real('X-y')]}')

# This answer was marked wrong (assuming I input it correctly)
# X-x, 15779
# X-y, 15049

