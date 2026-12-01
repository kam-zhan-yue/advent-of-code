from utils.solution import Solution
from collections import defaultdict

def part_one(sorted_map) -> int:
    return sorted_map[-1][0] * sorted_map[-2][0] * sorted_map[-3][0]

def part_two(sorted_map) -> int:
    return sorted_map[0][0] * sorted_map[1][0] * sorted_map[2][0]


def process_input(input_data: str):
    freq_map = defaultdict(int)
    lines = input_data.splitlines()
    for line in lines:
        val = int(line)
        freq_map[val] += 1
    sorted_map = sorted(freq_map.items(), key=lambda item: item[1])
    print(len(freq_map))
    return sorted_map

def solve(input_data: str) -> Solution:
    sorted_map = process_input(input_data)
    return Solution(
        part_1=part_one(sorted_map),
        part_2=part_two(sorted_map),
    )
