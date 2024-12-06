#!/usr/bin/env python3

import sys

def match_count(board, x, y):
    l1 = ''.join([board[y - 1][x - 1], board[y][x], board[y + 1][x + 1]])
    l2 = ''.join([board[y + 1][x - 1], board[y][x], board[y - 1][x + 1]])

    return (int(l1 == "MAS") | int(l1[::-1] == "MAS")) \
            & (int(l2 == "MAS") | int(l2[::-1] == "MAS"))

board: list[str] = sys.stdin.read().split()

print(board)

matches = 0
for y in range(1, len(board) - 1):
    for x in range(1, len(board[0]) - 1):
        count =match_count(board, x, y)
        if count != 0:
            print(x + 1, y + 1, count)
        matches += count

print(matches)
