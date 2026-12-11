from utils.solution import Solution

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

def part_two(data) -> int:
    # TODO: Implement this
    return 0
    # return part_one(data)

def solve(input_data: str) -> Solution:
    return Solution(
        part_1=part_one(Data(input_data, False)),
        part_2=part_two(Data(input_data, True)),
    )
