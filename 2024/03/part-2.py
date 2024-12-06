#!/usr/bin/env python3

import re
import sys

mem = sys.stdin.read()

sum = 0
enabled = True
for m in re.finditer(r'(mul\(\d+,\d+\)|(do|don\'t)\(\))', mem):
    if m[0].startswith('mul'):
        if not enabled:
            continue
        mm = re.match(r'mul\((\d+),(\d+)\)', m[0])
        sum += int(mm[1]) * int(mm[2])
    elif m[0].startswith("don't"):
        enabled = False
    elif m[0].startswith("do"):
        enabled = True

print(sum)
