from utils.solution import Solution
import re

def part_one(input_data: str) -> int:
    acc = 2026

    for line in input_data.splitlines():
        nums = [int(n) for n in re.findall(f"-?\\d+", line)]
        if "<" in line and acc >= nums[1]: continue
        if ">" in line and acc <= nums[1]: continue
        if "+" in line:
            acc += nums[0]
        else:
            acc = nums[0] - acc
    return acc

def part_two(input_data: str) -> int:
    return 2

def solve(input_data: str) -> Solution:
    return Solution(
        part_1=part_one(input_data),
        part_2=part_two(input_data),
    )
