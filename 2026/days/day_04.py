from utils.solution import Solution

def part_one(input_data: str) -> int:
    # for i in range(len(input_data)):
    #     for j in range(0, len(input_data), i):
    #         print(input_data[j:j+i])
    return 1

def part_two(input_data: str) -> int:
    return 2

def solve(input_data: str) -> Solution:
    return Solution(
        part_1=part_one(input_data),
        part_2=part_two(input_data),
    )
