#!/usr/bin/env python3

sample = True

if sample:
    seed = 'abcde'
    start = 60
    length = 8
else:
    seed = 'vpfbcgqd'
    start = 1400
    length = 16

# Running the same algorithm for part 2 would require at least 1TiB of
# RAM.

# start += 100000000000000

s = seed
n = 0
while len(s) < start + length:
    s += s[n:n*2+1][::-1]
    n += 1
    print(n, len(s))
    # print(s)

print()
print(s)
print((start - 1) * ' ' + length * '^')
print(s[start-1:start+length-1])
