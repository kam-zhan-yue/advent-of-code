from utils.solution import Solution
from itertools import combinations_with_replacement, product
import math

def to_octal(x: int) -> int:
    x_str = str(x)
    res = 0
    digits = []

    while x // 8 != 0:
        digits.append(x % 8)
        x //= 8
    digits.append(x % 8)

    res = sum([digits[d] * pow(10, d) for d in range(len(digits)-1, -1, -1)])
    return res

class Instruction:
    raw: str
    operation: str
    val_1: int
    val_2: int

    def __init__(self, instruction: str):
        self.raw = instruction
        instruction = instruction[1:-1]
        if instruction[0] == "*":
            self.operation = "*"
            self.val_1 = int(instruction[1::])
        elif instruction[0] == "/":
            self.operation = "/"
            self.val_1 = int(instruction[1::])
        elif len(instruction.split("->")) == 2:
            self.operation = "->"
            [val_1, val_2] = [int(i) for i in instruction.split("->")]
            self.val_1 = val_1
            self.val_2 = val_2
        elif instruction == "oct":
            self.operation = "oct"
        elif instruction == "bksp":
            self.operation = "bksp"
        else:
            self.operation = "+"
            self.val_1 = int(instruction)

    def apply(self, x: int) -> int:
        if self.operation == "+":
            if x == 0:
                return self.val_1
            else:
                return int(str(x) + str(self.val_1))
        if self.operation == "*":
            return x * self.val_1
        if self.operation == "/":
            return x // self.val_1
        if self.operation == "->":
            return int(str(x).replace(str(self.val_1), str(self.val_2)))
        if self.operation == "oct":
            return to_octal(x)
        if self.operation == "bksp":
            if x // 10 == 0:
                return 0
            else:
                return int(str(x)[:-1])
        print("This shouldn't happen")
        return x

    def __str__(self):
        return self.raw


def get_instructions(input_data: str):
    return [Instruction(data) for data in input_data.split(" ")]

def apply_instructions(instructions: list[Instructions]) -> int:
    res = 0
    for instruction in instructions:
        res = instruction.apply(res)
    return res

def part_one(instructions) -> int:
    res = set()
    for i in range(1, 4):
        for combo in product(instructions, repeat=i):
            val = apply_instructions(combo)
            res.add(val)
    return sum(res)

def part_two(instructions) -> int:
    seen = set()
    stack = [0]
    while stack:
        x = stack.pop()
        for instruction in instructions:
            n = instruction.apply(x)
            if n > 9999:
                n = x
            if n not in seen:
                seen.add(n)
                stack.append(n)
    return sum(seen)

def solve(input_data: str) -> Solution:
    instructions = get_instructions(input_data)
    return Solution(
        part_1=part_one(instructions),
        part_2=part_two(instructions),
    )
