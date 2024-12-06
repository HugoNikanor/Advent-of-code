#!/usr/bin/env python3

import sys
from dataclasses import dataclass
from typing import TypeVar

T = TypeVar('T')

@dataclass
class V2:
    x: int
    y: int

    def __add__(self, other):
        return V2(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        return V2(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):
        return self * scalar

def ref(board: list[list[T]], v: V2) -> T | None:
    if not (0 <= v.y < len(board)):
        return None
    if not (0 <= v.x < len(board[1])):
        return None
    return board[v.y][v.x]

board: list[str] = sys.stdin.read().split()

directions: list[V2] = []
for x in range(-1, 2):
    for y in range(-1, 2):
        if x == y == 0:
            continue
        directions.append(V2(x, y))

# find all 'X':es
xs = []
for y, line in enumerate(board):
    for x, char in enumerate(line):
        if char == 'X':
            xs.append(V2(x, y))


print(board)


matches = 0
for start in xs:
    for direction in directions:
        print('start =', start, 'direction =', direction)
        for i, target in enumerate('XMAS'[1:]):
            idx = start + direction * (i + 1)
            actual = ref(board, idx)
            print(f'board[{idx}] == {actual}, {target}')
            if target != actual:
                print('no-match')
                break
        else:
            print('match')
            matches += 1
        print()
    print()
    print()

print(matches)

