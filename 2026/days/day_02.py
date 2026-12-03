from collections import defaultdict
from utils.solution import Solution

waypoints = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

distance = {
    'r': 6,
    'o': 5,
    'y': 4,
    'g': 3,
    'b': 2,
    'v': 5,
}

def part_one(input_str: str) -> int:
    dist = 0
    x = 'r'
    for c in input_str:
        if c == x:
            dist += 6
        else:
            target = waypoints[c]
            curr = waypoints[x]
            if target > curr:
                dist += target - curr
            else:
                dist += 6 - curr + target
            x = c

    return dist


def part_two(input_str: str) -> int:
    s = defaultdict(int)
    for c in input_str:
        s[c] += 1
    new_str = ('r' * s['r'] 
               + 'v' * s['v'] 
               + 'b' * s['b'] 
               + 'g' * s['g']
               + 'y' * s['y']
               + 'o' * s['o']
               )
    return part_one(new_str)

def solve(input_data: str) -> Solution:
    return Solution(
        part_1=part_one(input_data),
        part_2=part_two(input_data),
    )
