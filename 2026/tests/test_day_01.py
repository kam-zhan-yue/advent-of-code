from days.day_03 import solve


# def test_part_2_1():
#     EXAMPLE_INPUT = """\
# ..#..
# .#.#.
# #...#
# .#.#.
# ..#..
# """
#     result = solve(EXAMPLE_INPUT)
#     assert result.part_2 == 2

def test_part_2_2():
    EXAMPLE_INPUT = """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""
    result = solve(EXAMPLE_INPUT)
    assert result.part_2 == 6

def test_part_2_3():
    EXAMPLE_INPUT = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
    result = solve(EXAMPLE_INPUT)
    assert result.part_2 == 6

def test_part_2_3():
    EXAMPLE_INPUT = """\
#######
#######
#######
#######
#######
#######
#######
"""
    result = solve(EXAMPLE_INPUT)
    assert result.part_2 == 196
