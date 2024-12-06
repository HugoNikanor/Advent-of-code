#!/usr/bin/env pytohn3:

import sys

def sgn(x):
    if x == 0:
        return 0
    return x // abs(x)

def subreport(report, exclude):
    return report[:exclude] + report[exclude + 1:]

def check_safe (report):
    last = report[0]
    direction = sgn(report[1] - last)
    for el in report[1:]:
        if sgn(el - last) != direction:
            return False
        if abs (el - last) < 1:
            return False
        if abs (el - last) > 3:
            return False
        last = el
    return True

reports = []

for line in sys.stdin.readlines():
    report = [int(e) for e in line.strip().split(' ')]
    reports.append(report)

safe_count = 0
for report in reports:
    print("report", report, end=' ')
    for skip in range(len(report)):
        if check_safe(subreport(report, skip)):
            safe_count += 1
            break
    else:
        # report was unsafe
        pass
    print()


print (safe_count)
