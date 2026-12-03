from utils.solution import Solution

from itertools import combinations

def part_one(grid, points) -> int:
    rows = len(grid)
    cols = len(grid[0])

    res = 0
    for i in range(rows):
        for j in range(cols):
            if (i, j) not in points:
                continue
            max_length = max(rows-i, cols-j)
            for x in range(1, max_length):
                if is_square(grid, i, j, x, points):
                    res += 1
    return res

def is_square(grid, row, col, length, points) -> bool:
    point = (row, col)
    return (
        (row, col) in points and
        (row + length, col) in points and
        (row, col + length) in points and
        (row + length, col + length) in points
    )

def part_two(grid, points) -> int:
    res = 0
    squares = set()
    for a, b in combinations(points, 2):
        square = get_square_rotated(a, b, points)
        if square:
            squares.add(square)
    return len(squares)

def get_square_rotated(a, b, points) -> bool:
    (ay, ax) = a
    (by, bx) = b

    dx = bx - ax
    dy = by - ay

    for sign in (1, -1):
        p1 = (ay - sign * dx, ax + sign * dy)
        p2 = (by - sign * dx, bx + sign * dy)

        if p1 in points and p2 in points:
            return frozenset((a, b, p1, p2))

    return None


def solve(input_data: str) -> Solution:
    grid = input_data.splitlines()
    points = set()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "#":
                points.add((i ,j))

    return Solution(
        part_1=part_one(grid, points),
        part_2=part_two(grid, points),
    )
