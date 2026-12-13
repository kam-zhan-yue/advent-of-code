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
    print(f"Processing: {instruction}")

    updated = []
    operator, condition = instruction.operator, instruction.condition
    x, y = instruction.x, instruction.y

    def apply(r: tuple[int, int]):
        (lo, hi) = r
        if operator == "+":
            return (lo - x, hi - x)
        return (x - hi, x - lo)

    for (lo, hi) in ranges:
        if condition == "<":
            skip = ((max(lo, y), hi))
            execute = ((lo, min(hi, y - 1)))
            print(f"Skip Range: {skip}")
            print(f"Execute Range: {execute}")
            if skip[0] <= skip[1]:
                updated.append(skip)
            (lo, hi) = apply(execute)
            if lo <= hi:
                updated.append((lo, hi))
        elif condition == ">":
            skip = (lo, min(hi, y))
            execute = (max(lo, y + 1), hi)
            print(f"Skip Range: {skip}")
            print(f"Execute Range: {execute}")
            if skip[0] <= skip[1]:
                updated.append(skip)
            (lo, hi) = apply(execute)
            if lo <= hi:
                updated.append((lo, hi))
        else:
            updated.append(apply((lo, hi)))

    print(f"Remaining: {" | ".join([f"({lo},{hi})" for (lo, hi) in updated])}")
    return updated


def merge_ranges(ranges: list[tuple[int, int]]):
    return ranges


def count_ranges(ranges: list[tuple[int, int]]):
    return len(ranges)


def part_one(instructions: list[Instruction]) -> int:
    return apply(2026, instructions)


def part_two(instructions: list[Instruction]) -> int:
    instructions = reversed(instructions)
    ranges = [(2026, 2026)]
    for i in instructions:
        ranges = apply_ranges(ranges, i)
        ranges = merge_ranges(ranges)
    print("===Ranges===")
    for i in ranges:
        print(i)
    return count_ranges(ranges)

def solve(input_data: str) -> Solution:
    instructions = [Instruction(line) for line in input_data.splitlines()]
    return Solution(
        part_1=part_one(instructions),
        part_2=part_two(instructions),
    )
