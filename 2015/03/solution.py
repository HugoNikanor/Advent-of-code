#!/usr/bin/env python3

with open('input') as f:
    data = f.read()


def part_1():
    houses = {}
    location = (0, 0)
    houses[location] = 1

    for c in data:
        match c:
            case '<':
                location = (location[0] - 1, location[1])
            case '>':
                location = (location[0] + 1, location[1])
            case '^':
                location = (location[0], location[1] - 1)
            case 'v':
                location = (location[0], location[1] + 1)
        try:
            houses[location] += 1
        except:
            houses[location] = 1

    print(len(houses))

def part_2():
    houses = {}
    locations = [(0, 0), (0, 0)]
    # active actor
    aa = 0
    houses[locations[0]] = 1
    houses[locations[1]] = 1

    for c in data:
        match c:
            case '<':
                locations[aa] = (locations[aa][0] - 1, locations[aa][1])
            case '>':
                locations[aa] = (locations[aa][0] + 1, locations[aa][1])
            case '^':
                locations[aa] = (locations[aa][0], locations[aa][1] - 1)
            case 'v':
                locations[aa] = (locations[aa][0], locations[aa][1] + 1)
        try:
            houses[locations[aa]] += 1
        except:
            houses[locations[aa]] = 1
        aa ^= 1

    print(len(houses))


part_1()
part_2()
