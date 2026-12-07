#!/usr/bin/env python3

import re
from typing import Literal
from v2 import V2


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


indexed_instructions: dict[str, Instruction] = {}
for instruction in instructions:
    # print(instruction)
    indexed_instructions[instruction[1]] = instruction


known_locations: dict[str, V2] = {}


def get_location(name: str) -> V2:
    # print(name)
    if v := known_locations.get(name):
        return v
    else:
        match indexed_instructions[name]:
            case ('at', _, v):
                known_locations[name] = v
                return v
            case ('from', _, dv, other):
                v = get_location(other) + dv
                known_locations[name] = v
                return v
            case ('between', _, a, b):
                v = (get_location(a) + get_location(b)) / 2
                known_locations[name] = v
                return v


# Part 1
print(get_location('SHOVEL'))


def to_gv():
    with open('vis.gv', 'w') as f:
        print("""
              digraph G {
                  graph [layout=neato]
                  node[style=filled, fillcolor=lightblue]
              """, file=f)
        for instruction in instructions:
            print(f'{instruction[1]} [style=""];', file=f)
            match instruction:
                case ('at', _, _):
                    pass
                case ('from', name, _, other):
                    print(f'{name} -> {other};', file=f)
                case ('between', name, a, b):
                    print(f'{name} -> {{ {a} {b} }};', file=f)

        print("""
              }
              """, file=f)
