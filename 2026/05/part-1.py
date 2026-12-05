#!/usr/bin/env python3

import sys
import re
from dataclasses import dataclass


class ProcOct:
    def run(_self, s):
        return f'{int(s):o}'

    def __str__(_self):
        return "[oct]"


class ProcBksp:
    def run(_self, s):
        return s[:-1] or '0'

    def __str__(_self):
        return "[bksp]"


@dataclass
class ProcMul:
    scalar: int

    def run(self, s):
        return str(int(s) * self.scalar)

    def __str__(self):
        return f'[*{self.scalar}]'


@dataclass
class ProcDiv:
    dividend: int

    def run(self, s):
        return str(int(int(s) / self.dividend))

    def __str__(self):
        return f'[/{self.dividend}]'


@dataclass
class ProcReplace:
    l: str
    r: str

    def run(self, s):
        return ''.join(self.r if c == self.l else c for c in s)

    def __str__(self):
        return f'[{self.l}->{self.r}]'


@dataclass
class ProcAppend:
    digit: str

    def run(self, s):
        if s == '0':
            return self.digit
        else:
            return s + self.digit

    def __str__(self):
        return f'[{self.digit}]'


@dataclass
class ProcNone:
    def run(self, s):
        return s

    def __str__(self):
        return ''


def parse_operation(token):
    if token == 'oct':
        return ProcOct()
    elif token == 'bksp':
        return ProcBksp()
    elif re.match(r'[*]\d+', token):
        return ProcMul(scalar=int(token[1:]))
    elif re.match(r'[/]\d+', token):
        return ProcDiv(dividend=int(token[1:]))
    elif re.match(r'\d+->\d+', token):
        l, r = token.split('->')
        return ProcReplace(l=l, r=r)
    elif re.match(r'\d+', token):
        return ProcAppend(token)
    else:
        raise Exception(f'Invalid token: `{token}`')


# part 1
def run_operations(base, *ops):
    value = base
    for op in ops:
        value = op.run(value)
    return value


def run_everything(ops):
    values = set(['0'])
    results = set()
    while values:
        results |= values
        values = set(v for v in (op.run(v)
                                 for v in values
                                 for op in ops)
                     if len(v) < 5 and v not in results)
    return results


for filename in sys.argv[1::]:
    with open(filename) as f:
        line = f.readline().strip()

    operations = [parse_operation(token[1:-1]) for token in line.split(' ')]

    # Part 1
    print([str(op) for op in operations])

    results = {}
    for op1 in operations:
        for op2 in operations + [ProcNone()]:
            for op3 in operations + [ProcNone()]:
                results[run_operations('0', op1, op2, op3)] = [op1, op2, op3]

    for (result, ops) in sorted(results.items(), key=lambda x: int(x[0])):
        print(f'{result}: {''.join(str(x) for x in ops)}')

    print(sum(map(int, results.keys())))

    # Part 2
    print(sum(int(x) for x in run_everything(operations)))
