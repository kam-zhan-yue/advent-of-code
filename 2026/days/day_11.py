# Reference: https://github.com/MuhammadSaadSiddique/AdventofCode/blob/main/2026/11/code.py
import re
from utils.solution import Solution

class Instruction:
    raw: str
    x: int
    y: int
    operator: str
    condition: str

    def __init__(self, line: str):
        self.raw = line
        nums = [int(n) for n in re.findall(f"-?\\d+", line)]
        self.condition = ""
        self.y = 0
        self.x = nums[0]
        if "<" in line:
            self.condition = "<"
            self.y = nums[1]
        elif ">" in line:
            self.condition = ">"
            self.y = nums[1]
        if "+" in line:
            self.operator = "+"
        else:
            self.operator = "-"

    def __str__(self):
        return self.raw


def apply(val: int, instructions: list[Instruction]) -> int:
    acc = val
    for i in instructions:
        if i.condition == "<" and acc >= i.y: continue
        if i.condition == ">" and acc <= i.y: continue
        if i.operator == "+":
            acc += i.x
        else:
            acc = i.x - acc
    return acc


def apply_ranges(ranges: list[tuple[int, int]], instruction: Instruction):
    updated = []
    operator, condition = instruction.operator, instruction.condition
    x, y = instruction.x, instruction.y

    def apply(r: tuple[int, int]):
        (lo, hi) = r
        if operator == "+":
            return (lo - x, hi - x)
        return (x - hi, x - lo)

    for (lo, hi) in ranges:
        # Case 1: The operation was applied.
        # This means that the previous acc must satisfy:
        # 1. The condition (if any)
        # 2. Map into [L, R] into the action
        (l, h) = apply((lo, hi))

        # Then, we restrict it by the condition
        if condition == "<":
            (l, h) = (l, min(h, y - 1))
        elif condition == ">":
            (l, h) = (max(l, y + 1), h)

        if l <= h:
            updated.append((l, h))

        # Case 2: The operation was not applied
        # This can only happen if there is a condition
        if condition != "":
            (l, h) = (lo, hi)
            if condition == "<":
                # condition not met, so prev >= y
                (l, h) = (max(lo, y), hi)
            else:
                # condition was met, so prev <= y
                (l, h) = (lo, min(hi, y))
            if l <= h:
                updated.append((l, h))
    return updated


def merge_ranges(ranges: list[tuple[int, int]]):
    ranges.sort()
    merged = []

    for (curr_lo, curr_hi) in ranges:
        if not merged:
            merged.append((curr_lo, curr_hi))
        else:
            prev_lo, prev_hi = merged[-1]
            if curr_lo <= prev_hi + 1:
                merged[-1] = (prev_lo, max(prev_hi, curr_hi))
            else:
                merged.append((curr_lo, curr_hi))
    return merged


def count_ranges(ranges: list[tuple[int, int]]):
    res = 0
    for (lo, hi) in ranges:
        res += hi - lo + 1
    return res


def part_one(instructions: list[Instruction]) -> int:
    return apply(2026, instructions)


def part_two(instructions: list[Instruction]) -> int:
    instructions = reversed(instructions)
    ranges = [(2026, 2026)]
    for i in instructions:
        ranges = apply_ranges(ranges, i)
        ranges = merge_ranges(ranges)
    return count_ranges(ranges)

def solve(input_data: str) -> Solution:
    instructions = [Instruction(line) for line in input_data.splitlines()]
    return Solution(
        part_1=part_one(instructions),
        part_2=part_two(instructions),
    )
