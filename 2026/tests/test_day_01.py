from days.day_01 import solve


EXAMPLE_INPUT = """\
1abc2
pqr3stu8vwx
a1b2c3d4e5
treb7uchet
"""


def test_part_1():
    result = solve(EXAMPLE_INPUT)
    assert result.part_1 == 142


def test_part_2():
    result = solve(EXAMPLE_INPUT)
    assert result.part_2 == 142
