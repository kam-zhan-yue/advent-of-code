from days.day_05 import solve, get_instructions, apply_instructions

def test_part_1():
    result = solve("[9] [*9] [/2] [1->9] [oct] [bksp]")
    assert result.part_1 == 4268

def test_part_1_1():
    instructions = get_instructions("[9] [oct] [bksp]")
    result = apply_instructions(instructions)
    assert result == 1

def test_part_1_2():
    instructions = get_instructions("[9] [oct]")
    result = apply_instructions(instructions)
    assert result == 11

def test_part_1_3():
    instructions = get_instructions("[9] [9] [oct]")
    result = apply_instructions(instructions)
    assert result == 143

def test_part_2():
    result = solve("[9] [*9] [/2] [1->9] [oct] [bksp]")
    assert result.part_2 == 35332647
