from days.day_01 import solve


EXAMPLE_INPUT = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def test_part_1():
    result = solve(EXAMPLE_INPUT)
    assert result.part_1 == 186276


def test_part_2():
    result = solve(EXAMPLE_INPUT)
    assert result.part_2 == 193050
