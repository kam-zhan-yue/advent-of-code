from days.day_09 import solve

INPUT_TINY = """F-7
|#|
L-J
"""

INPUT_SHORT = """F-7#..
......
F...F.
L..7..
......
...#..
"""

INPUT = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

def test_part_1_1():
    result = solve(INPUT_TINY)
    assert result.part_1 == 50104

def test_part_1_2():
    result = solve(INPUT)
    assert result.part_1 == 1853455

# TODO: Solve
# def test_part_2_1():
#     result = solve(INPUT_SHORT)
#     assert result.part_2 == 662985

# def test_part_2_2():
#     result = solve(INPUT)
#     assert result.part_2 == 2663193
