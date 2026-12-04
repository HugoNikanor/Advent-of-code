#!/usr/bin/env python3

sum = 0
with open('input') as f:
    for line in f:
        l, w, h = map(int, line.strip().split('x'))
        sum += 2*l*w + 2*w*h + 2*h*l + min(l*w, w*h, h*l)

print(sum)

len = 0
with open('input') as f:
    for line in f:
        l, w, h = map(int, line.strip().split('x'))
        len += 2 * (l + w + h - max(l, w, h)) + l * w * h
print(len)
