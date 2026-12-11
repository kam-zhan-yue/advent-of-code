from days.day_09 import solve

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

def test_part_1():
    result = solve(INPUT)
    assert result.part_1 == 1853455
