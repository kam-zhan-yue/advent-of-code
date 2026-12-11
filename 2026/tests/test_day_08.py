from days.day_08 import solve

INPUT = """Seed: abcde
Password start: 60
Password length: 8
"""

def test_part_1():
    result = solve(INPUT)
    assert result.part_1 == "dceacbed"

def test_part_2():
    result = solve(INPUT)
    assert result.part_2 == "edebcaac"
