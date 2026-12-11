from utils.solution import Solution
import math

class Data:
    seed: str
    start: int
    length: int
    def __init__(self, input_str: str, add: bool):
        lines = input_str.splitlines()
        self.seed = lines[0].replace("Seed: ", "")
        self.start = int(lines[1].replace("Password start: ", ""))
        self.length = int(lines[2].replace("Password length: ", ""))
        if add:
            self.start += 100000000000000

def part_one(data: str) -> int:
    line = data.seed
    i = 0
    n = 1
    while len(line) < data.start + data.length:
        to_add = line[i:i+n]
        to_add = to_add[::-1]
        line = line + to_add
        i += 1
        n += 1
    return line[data.start-1:data.start+data.length-1]


def get_char(seed, i) -> str:
    if i <= len(seed):
        return seed[i-1]
    # Get the step at which this index was added using triangular numbers
    tri = i - len(seed)
    step = math.ceil((math.sqrt(8 * tri + 1) - 1) / 2)

    # Get the length of all previous steps to determine the index's position
    M = step - 1
    base = len(seed) + (M * (M + 1)) // 2
    pos = i - base

    # The duplication would have started at the index of the step (minus one)
    start = (step - 1)
    # With a length of step - 1
    end = start + (step - 1)
    # Then, we want to work backwards, since the duplication is reversed
    next_index = end - pos + 2

    return get_char(seed, next_index)

def part_two(data) -> int:
    return "".join([get_char(data.seed, i) for i in range(data.start, data.start + data.length)])

def solve(input_data: str) -> Solution:
    return Solution(
        part_1=part_one(Data(input_data, False)),
        part_2=part_two(Data(input_data, True)),
    )
