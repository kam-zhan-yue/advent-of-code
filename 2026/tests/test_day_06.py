from days.day_06 import solve

INPUT = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

def test_part_1():
    result = solve(INPUT)
    assert result.part_1 == 6
