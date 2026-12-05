from utils.solution import Solution

def get_instructions(line: str) -> int:
    for i in range(1, len(line) + 1):
        can_return = True
        for j in range(i):
            c = line[j]
            s = set({c}) if c != '?' else set()
            for x in range(j, len(line), i):
                if line[x] != '?':
                    s.add(line[x])
            if len(s) > 1:
                can_return = False
                break
        if can_return:
            return i
        
    return len(line)

def part_one(input_data: str) -> int:
    lines = input_data.splitlines()
    return sum([get_instructions(line) for line in lines])

def part_two(input_data: str) -> int:
    return get_instructions(input_data.replace("\n", ""))

def solve(input_data: str) -> Solution:
    return Solution(
        part_1=part_one(input_data),
        part_2=part_two(input_data),
    )
